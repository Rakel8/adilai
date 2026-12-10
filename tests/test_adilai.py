"""Automated verification suite for AdilAI core modules, Phase 2 reproduction, and Streamlit UI."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from streamlit.testing.v1 import AppTest

from src.data_loader import (
    DEFAULT_DATA_PATH,
    FEATURE_ALLOWLIST,
    GENDER_LABELS,
    SENSITIVE_PRIMARY,
    TARGET_COL,
    DatasetValidationError,
    load_dataset,
    prepare_split,
)
from src.ethics import build_markdown_audit_report, generate_ethical_observations
from src.fairness import compare_audits, evaluate_model
from src.mitigation import compute_reweighing_weights
from src.modeling import train_baseline_model, train_reweighed_model

ROOT_DIR = Path(__file__).resolve().parent.parent
POC_RESULTS_PATH = ROOT_DIR / "experiments" / "poc_results.json"


# --- 1. Dataset schema, allowlist & error handling ---


def test_feature_allowlist_excludes_leakage_and_gender() -> None:
    forbidden = {
        TARGET_COL,
        SENSITIVE_PRIMARY,
        "Target",
        "Debtor",
        "Tuition fees up to date",
        "Unemployment rate",
        "Inflation rate",
        "GDP",
        "Nacionality",
        "International",
        "Marital Status",
        "Curricular units 1st sem (grade)",
        "Curricular units 2nd sem (grade)",
    }
    assert len(FEATURE_ALLOWLIST) == 14
    assert set(FEATURE_ALLOWLIST).isdisjoint(forbidden)


def test_load_dataset_valid_uci697() -> None:
    df = load_dataset(DEFAULT_DATA_PATH)
    assert df.shape == (4424, 37)
    assert set(FEATURE_ALLOWLIST).issubset(df.columns)
    assert set(df[TARGET_COL].unique()) == {0, 1}


def test_load_dataset_missing_file_raises() -> None:
    with pytest.raises(DatasetValidationError):
        load_dataset(ROOT_DIR / "data" / "raw" / "does_not_exist.csv")


def test_load_dataset_invalid_schema_and_target_raises(tmp_path: Path) -> None:
    bad_schema = tmp_path / "bad_schema.csv"
    bad_schema.write_text("col_a,col_b\n1,2\n", encoding="utf-8")
    with pytest.raises(DatasetValidationError):
        load_dataset(bad_schema)

    bad_target = tmp_path / "bad_target.csv"
    cols = list(FEATURE_ALLOWLIST) + [TARGET_COL, SENSITIVE_PRIMARY]
    row1 = ["1"] * len(cols)
    row2 = ["2"] * len(cols)  # target=2 is invalid non-binary
    bad_target.write_text(
        ",".join(cols) + "\n" + ",".join(row1) + "\n" + ",".join(row2) + "\n",
        encoding="utf-8",
    )
    with pytest.raises(DatasetValidationError):
        load_dataset(bad_target)


# --- 2. Deterministic split ---


def test_prepare_split_is_deterministic() -> None:
    df = load_dataset(DEFAULT_DATA_PATH)
    s1 = prepare_split(df)
    s2 = prepare_split(df)
    assert len(s1.X_train) == 3539
    assert len(s1.X_test) == 885
    pd.testing.assert_frame_equal(s1.X_train, s2.X_train)
    pd.testing.assert_frame_equal(s1.X_test, s2.X_test)
    pd.testing.assert_series_equal(s1.y_train, s2.y_train)
    pd.testing.assert_series_equal(s1.s_gender_test, s2.s_gender_test)


# --- 3. Reweighing formula, invariants & empty-cell errors ---


def test_reweighing_hand_checked_fixture_and_invariants() -> None:
    # 8 samples:
    # A=0: 4 samples (3 with Y=1, 1 with Y=0) -> P(A=0)=0.5
    # A=1: 4 samples (1 with Y=1, 3 with Y=0) -> P(A=1)=0.5
    # Overall P(Y=1)=0.5, P(Y=0)=0.5
    # Expected W(0,1) = (0.5*0.5)/(3/8) = 2/3
    # Expected W(0,0) = (0.5*0.5)/(1/8) = 2.0
    # Expected W(1,1) = (0.5*0.5)/(1/8) = 2.0
    # Expected W(1,0) = (0.5*0.5)/(3/8) = 2/3
    s = np.array([0, 0, 0, 0, 1, 1, 1, 1])
    y = np.array([1, 1, 1, 0, 1, 0, 0, 0])

    res = compute_reweighing_weights(y, s)
    assert res.mean_weight == pytest.approx(1.0, abs=1e-9)
    assert np.all(res.weights > 0)
    assert res.cell_weights["A=0, Y=1"] == pytest.approx(2.0 / 3.0, abs=1e-9)
    assert res.cell_weights["A=0, Y=0"] == pytest.approx(2.0, abs=1e-9)
    assert res.cell_weights["A=1, Y=1"] == pytest.approx(2.0, abs=1e-9)
    assert res.cell_weights["A=1, Y=0"] == pytest.approx(2.0 / 3.0, abs=1e-9)


def test_reweighing_empty_cell_and_invalid_inputs_raise() -> None:
    # Cell (A=1, Y=1) is empty -> must raise ValueError, not silently return 1.0
    s = np.array([0, 0, 1, 1])
    y = np.array([1, 0, 0, 0])
    with pytest.raises(ValueError, match="kosong"):
        compute_reweighing_weights(y, s)

    with pytest.raises(ValueError):
        compute_reweighing_weights(np.array([]), np.array([]))

    with pytest.raises(ValueError):
        compute_reweighing_weights(np.array([0, 1]), np.array([0, 0]))  # only 1 group


# --- 4. Fairness evaluation fixtures & undefined metric handling ---


def test_evaluate_model_hand_checked_fixture() -> None:
    # Group A: y=[1, 1, 0, 0], pred=[1, 0, 1, 0] -> sel=0.5, TPR=0.5, FPR=0.5, FNR=0.5
    # Group B: y=[1, 1, 0, 0], pred=[1, 1, 0, 0] -> sel=0.5, TPR=1.0, FPR=0.0, FNR=0.0
    # Overall Acc = 6/8 = 0.75, BalAcc = 0.75, DPD = |0.5-0.5|=0.0, EOD = max(|0.5-1.0|, |0.5-0.0|)=0.5
    y_true = np.array([1, 1, 0, 0, 1, 1, 0, 0])
    y_pred = np.array([1, 0, 1, 0, 1, 1, 0, 0])
    sens = np.array(["A", "A", "A", "A", "B", "B", "B", "B"])

    res = evaluate_model(y_true, y_pred, sens)
    assert res["overall"]["accuracy"] == pytest.approx(0.75, abs=1e-9)
    assert res["overall"]["balanced_accuracy"] == pytest.approx(0.75, abs=1e-9)
    assert res["fairness"]["demographic_parity_difference"] == pytest.approx(0.0, abs=1e-9)
    assert res["fairness"]["equalized_odds_difference"] == pytest.approx(0.5, abs=1e-9)
    assert res["by_group"]["A"]["tpr"] == pytest.approx(0.5, abs=1e-9)
    assert res["by_group"]["B"]["fpr"] == pytest.approx(0.0, abs=1e-9)
    assert res["undefined_metrics"] == {}


def test_evaluate_model_does_not_substitute_zero_for_undefined_metrics() -> None:
    # Group B has NO positive actual labels (n_pos = 0) -> TPR_B, FNR_B, and EOD are undefined (None)
    y_true = np.array([1, 0, 0, 0])
    y_pred = np.array([1, 0, 1, 0])
    sens = np.array(["A", "A", "B", "B"])

    res = evaluate_model(y_true, y_pred, sens)
    assert res["by_group"]["B"]["tpr"] is None
    assert res["by_group"]["B"]["fnr"] is None
    assert res["fairness"]["equalized_odds_difference"] is None
    assert "equalized_odds_difference" in res["undefined_metrics"]
    # DPD is still well-defined: |0.5 - 0.5| = 0.0
    assert res["fairness"]["demographic_parity_difference"] == pytest.approx(0.0, abs=1e-9)

    # Single subgroup -> DPD and EOD both None
    res_single = evaluate_model(np.array([1, 0]), np.array([1, 0]), np.array(["Only", "Only"]))
    assert res_single["fairness"]["demographic_parity_difference"] is None
    assert res_single["fairness"]["equalized_odds_difference"] is None


# --- 5. Reproduction of Phase 2 experimental metrics ---


def test_reproduces_phase2_poc_metrics_within_tolerance() -> None:
    expected = json.loads(POC_RESULTS_PATH.read_text(encoding="utf-8"))

    df = load_dataset(DEFAULT_DATA_PATH)
    split = prepare_split(df)

    base_model = train_baseline_model(split.X_train, split.y_train)
    rw_res = compute_reweighing_weights(split.y_train, split.s_gender_train)
    rw_model = train_reweighed_model(split.X_train, split.y_train, rw_res.weights)

    base_eval = evaluate_model(
        split.y_test, base_model.predict(split.X_test), split.s_gender_test, GENDER_LABELS
    )
    rw_eval = evaluate_model(
        split.y_test, rw_model.predict(split.X_test), split.s_gender_test, GENDER_LABELS
    )

    exp_base = expected["primary_gender_excluded"]["baseline"]
    exp_rw = expected["primary_gender_excluded"]["reweighed"]

    for metric in ["accuracy", "balanced_accuracy", "precision", "recall", "f1", "selection_rate"]:
        assert base_eval["overall"][metric] == pytest.approx(exp_base["overall"][metric], abs=1e-4)
        assert rw_eval["overall"][metric] == pytest.approx(exp_rw["overall"][metric], abs=1e-4)

    for f_metric in ["demographic_parity_difference", "equalized_odds_difference"]:
        assert base_eval["fairness"][f_metric] == pytest.approx(exp_base["fairness"][f_metric], abs=1e-4)
        assert rw_eval["fairness"][f_metric] == pytest.approx(exp_rw["fairness"][f_metric], abs=1e-4)

    assert base_eval["by_group"]["Perempuan (0)"]["tpr"] == pytest.approx(
        exp_base["by_group"]["Female (0)"]["tpr"], abs=1e-4
    )
    assert rw_eval["by_group"]["Perempuan (0)"]["tpr"] == pytest.approx(
        exp_rw["by_group"]["Female (0)"]["tpr"], abs=1e-4
    )
    assert rw_eval["by_group"]["Laki-laki (1)"]["tpr"] == pytest.approx(
        exp_rw["by_group"]["Male (1)"]["tpr"], abs=1e-4
    )

    comp = compare_audits(base_eval, rw_eval)
    assert comp["leveling_down_detected"] is True


# --- 6. Metric-driven ethical warning logic ---


def test_ethical_observations_respond_to_metrics_and_no_certification() -> None:
    base_eval = {
        "overall": {
            "accuracy": 0.75,
            "balanced_accuracy": 0.58,
            "precision": 0.50,
            "recall": 0.25,
            "f1": 0.33,
            "confusion_matrix": {"tn": 60, "fp": 5, "fn": 15, "tp": 5},
        },
        "fairness": {"demographic_parity_difference": 0.14, "equalized_odds_difference": 0.20},
        "by_group": {
            "Perempuan (0)": {"tpr": 0.30, "fnr": 0.70},
            "Laki-laki (1)": {"tpr": 0.10, "fnr": 0.90},
        },
    }
    mit_eval = {
        "overall": {
            "accuracy": 0.74,
            "balanced_accuracy": 0.55,
            "precision": 0.43,
            "recall": 0.18,
            "f1": 0.25,
            "confusion_matrix": {"tn": 61, "fp": 4, "fn": 17, "tp": 3},
        },
        "fairness": {"demographic_parity_difference": 0.11, "equalized_odds_difference": 0.13},
        "by_group": {
            "Perempuan (0)": {"tpr": 0.20, "fnr": 0.80},
            "Laki-laki (1)": {"tpr": 0.10, "fnr": 0.90},
        },
    }

    obs = generate_ethical_observations(
        base_eval, mit_eval, sensitive_name="Displaced", is_secondary=True
    )
    titles = " ".join(o.title for o in obs)
    assert "Leveling-Down" in titles
    assert "Recall Rendah" in titles
    assert "Mitigasi Dioptimalkan untuk Gender, Bukan 'Displaced'" in titles

    report = build_markdown_audit_report(base_eval, mit_eval, "Displaced", obs)
    assert "bukan sertifikasi kepatuhan syariah" in report.lower()


# --- 7. Streamlit AppTest startup & tab smoke test ---


def test_streamlit_app_startup_and_five_tabs() -> None:
    at = AppTest.from_file(str(ROOT_DIR / "app.py"), default_timeout=30)
    at.run()

    assert not at.exception
    assert len(at.tabs) == 5
    tab_labels = [t.label for t in at.tabs]
    assert tab_labels == [
        "Ringkasan",
        "Eksplorasi Dataset",
        "Evaluasi Model",
        "Audit dan Mitigasi Bias",
        "Etika Islam dan Batasan Metodologis",
    ]
    assert any("AdilAI" in t.value for t in at.title)
    assert len(at.warning) >= 1
    assert len(at.metric) >= 12
    assert len(at.dataframe) >= 4

    # Exercise secondary attribute selectors across Tabs 2, 4, and 5
    at.selectbox(key="eda_attr_select").set_value("Displaced")
    at.radio(key="audit_attr_radio").set_value("Displaced")
    at.selectbox(key="ethics_attr_select").set_value("Displaced")
    at.run()
    assert not at.exception
    assert any("Mitigasi Dioptimalkan untuk Gender" in c.value for c in at.error)
    assert any("Audit Sekunder (Read-Only)" in i.value for i in at.info)

    at.radio(key="audit_attr_radio").set_value("Age Group")
    at.run()
    assert not at.exception
