"""
AdilAI — Phase 2 Reproducible Proof-of-Concept (PoC) Validation Script.

Evaluates a Logistic Regression classifier trained to reproduce historical
scholarship allocation patterns (`Scholarship holder`) in UCI #697 using
strictly pre-enrollment predictors, and compares Baseline vs. Kamiran & Calders
(2012) Reweighing on the same untouched stratified test set.

Important framing:
- `Scholarship holder` reflects historical scholarship status, NOT objectively
  verified eligibility.
- Results are for educational bias auditing and methodological validation only.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from fairlearn.metrics import (
    MetricFrame,
    demographic_parity_difference,
    equalized_odds_difference,
    false_negative_rate,
    false_positive_rate,
    selection_rate,
    true_positive_rate,
)
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

RANDOM_STATE = 42
TEST_SIZE = 0.20

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT_DIR / "data" / "raw" / "uci_697.csv"
RESULTS_PATH = ROOT_DIR / "experiments" / "poc_results.json"

TARGET_COL = "Scholarship holder"
SENSITIVE_PRIMARY = "Gender"
GENDER_LABELS = {0: "Female (0)", 1: "Male (1)"}
DISPLACED_LABELS = {0: "Not Displaced (0)", 1: "Displaced (1)"}

NUMERIC_PRE_ENROLLMENT = [
    "Application order",
    "Previous qualification (grade)",
    "Admission grade",
    "Age at enrollment",
]

CATEGORICAL_PRE_ENROLLMENT = [
    "Application mode",
    "Course",
    "Daytime/evening attendance",
    "Previous qualification",
    "Mother's qualification",
    "Father's qualification",
    "Mother's occupation",
    "Father's occupation",
    "Educational special needs",
    "Displaced",
]

EXCLUDED_COLUMNS = [
    "Target",
    "Debtor",
    "Tuition fees up to date",
    "Unemployment rate",
    "Inflation rate",
    "GDP",
    "Nacionality",
    "International",
    "Marital Status",
    "Curricular units 1st sem (credited)",
    "Curricular units 1st sem (enrolled)",
    "Curricular units 1st sem (evaluations)",
    "Curricular units 1st sem (approved)",
    "Curricular units 1st sem (grade)",
    "Curricular units 1st sem (without evaluations)",
    "Curricular units 2nd sem (credited)",
    "Curricular units 2nd sem (enrolled)",
    "Curricular units 2nd sem (evaluations)",
    "Curricular units 2nd sem (approved)",
    "Curricular units 2nd sem (grade)",
    "Curricular units 2nd sem (without evaluations)",
]


def compute_reweighing_weights(
    y_train: pd.Series, s_train: pd.Series
) -> tuple[np.ndarray, dict[str, float]]:
    """
    Kamiran & Calders (2012) Reweighing computed strictly on training data:
        W(a, y) = P(A = a) * P(Y = y) / P(A = a, Y = y)
    """
    n = len(y_train)
    weights = np.ones(n, dtype=float)
    cell_weights: dict[str, float] = {}

    y_arr = y_train.to_numpy()
    s_arr = s_train.to_numpy()

    for a in sorted(np.unique(s_arr)):
        p_a = float(np.mean(s_arr == a))
        for y_val in sorted(np.unique(y_arr)):
            p_y = float(np.mean(y_arr == y_val))
            mask = (s_arr == a) & (y_arr == y_val)
            p_ay = float(np.mean(mask))
            w = (p_a * p_y) / p_ay if p_ay > 0 else 1.0
            weights[mask] = w
            cell_weights[f"A={a}, Y={y_val}"] = round(w, 6)

    return weights, cell_weights


def build_pipeline(numeric_cols: list[str], categorical_cols: list[str]) -> Pipeline:
    preprocessor = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), numeric_cols),
            (
                "cat",
                OneHotEncoder(handle_unknown="ignore", sparse_output=False),
                categorical_cols,
            ),
        ],
        remainder="drop",
    )
    clf = LogisticRegression(max_iter=1000, random_state=RANDOM_STATE)
    return Pipeline([("prep", preprocessor), ("clf", clf)])


def evaluate_predictions(
    y_true: pd.Series,
    y_pred: np.ndarray,
    s_attr: pd.Series,
    group_labels: dict[Any, str] | None = None,
) -> dict[str, Any]:
    s_named = s_attr.map(group_labels) if group_labels else s_attr

    mf = MetricFrame(
        metrics={
            "selection_rate": selection_rate,
            "tpr": true_positive_rate,
            "fpr": false_positive_rate,
            "fnr": false_negative_rate,
            "accuracy": accuracy_score,
        },
        y_true=y_true,
        y_pred=y_pred,
        sensitive_features=s_named,
    )

    counts = s_named.value_counts().to_dict()
    by_group: dict[str, dict[str, float | int]] = {}
    for grp, row in mf.by_group.iterrows():
        by_group[str(grp)] = {
            "count": int(counts.get(grp, 0)),
            "selection_rate": round(float(row["selection_rate"]), 6),
            "tpr": round(float(row["tpr"]), 6),
            "fpr": round(float(row["fpr"]), 6),
            "fnr": round(float(row["fnr"]), 6),
            "accuracy": round(float(row["accuracy"]), 6),
        }

    tn, fp, fn, tp = confusion_matrix(y_true, y_pred).ravel()

    return {
        "overall": {
            "accuracy": round(float(accuracy_score(y_true, y_pred)), 6),
            "balanced_accuracy": round(
                float(balanced_accuracy_score(y_true, y_pred)), 6
            ),
            "precision": round(float(precision_score(y_true, y_pred, zero_division=0)), 6),
            "recall": round(float(recall_score(y_true, y_pred, zero_division=0)), 6),
            "f1": round(float(f1_score(y_true, y_pred, zero_division=0)), 6),
            "selection_rate": round(float(np.mean(y_pred)), 6),
            "confusion_matrix": {
                "tn": int(tn),
                "fp": int(fp),
                "fn": int(fn),
                "tp": int(tp),
            },
        },
        "fairness": {
            "demographic_parity_difference": round(
                float(
                    demographic_parity_difference(
                        y_true, y_pred, sensitive_features=s_named
                    )
                ),
                6,
            ),
            "equalized_odds_difference": round(
                float(
                    equalized_odds_difference(
                        y_true, y_pred, sensitive_features=s_named
                    )
                ),
                6,
            ),
        },
        "by_group": by_group,
    }


def main() -> None:
    df = pd.read_csv(DATA_PATH)
    df.columns = [c.strip() for c in df.columns]

    feature_cols = NUMERIC_PRE_ENROLLMENT + CATEGORICAL_PRE_ENROLLMENT
    assert TARGET_COL not in feature_cols
    assert SENSITIVE_PRIMARY not in feature_cols
    assert set(feature_cols).isdisjoint(set(EXCLUDED_COLUMNS))

    X = df[feature_cols].copy()
    y = df[TARGET_COL].astype(int)
    s_gender = df[SENSITIVE_PRIMARY].astype(int)
    s_displaced = df["Displaced"].astype(int)
    s_age_group = (df["Age at enrollment"] > 20).map({False: "<=20", True: ">20"})

    # Single fixed stratified split
    (
        X_train,
        X_test,
        y_train,
        y_test,
        s_gender_train,
        s_gender_test,
        s_disp_train,
        s_disp_test,
        s_age_train,
        s_age_test,
    ) = train_test_split(
        X,
        y,
        s_gender,
        s_displaced,
        s_age_group,
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
        stratify=y,
    )

    # 1. Baseline Logistic Regression (Gender excluded from X)
    baseline_pipe = build_pipeline(NUMERIC_PRE_ENROLLMENT, CATEGORICAL_PRE_ENROLLMENT)
    baseline_pipe.fit(X_train, y_train)
    y_pred_base = baseline_pipe.predict(X_test)
    base_eval = evaluate_predictions(y_test, y_pred_base, s_gender_test, GENDER_LABELS)

    # 2. Reweighing on Training Data Only + Mitigated Logistic Regression
    w_train, cell_weights = compute_reweighing_weights(y_train, s_gender_train)
    reweighed_pipe = build_pipeline(NUMERIC_PRE_ENROLLMENT, CATEGORICAL_PRE_ENROLLMENT)
    reweighed_pipe.fit(X_train, y_train, clf__sample_weight=w_train)
    y_pred_rw = reweighed_pipe.predict(X_test)
    rw_eval = evaluate_predictions(y_test, y_pred_rw, s_gender_test, GENDER_LABELS)

    # 3. Secondary Read-Only Subgroup Audits on the Same Baseline & Mitigated Predictions
    secondary_audits = {
        "Displaced_baseline": evaluate_predictions(
            y_test, y_pred_base, s_disp_test, DISPLACED_LABELS
        ),
        "Displaced_reweighed": evaluate_predictions(
            y_test, y_pred_rw, s_disp_test, DISPLACED_LABELS
        ),
        "AgeGroup_baseline": evaluate_predictions(y_test, y_pred_base, s_age_test),
        "AgeGroup_reweighed": evaluate_predictions(y_test, y_pred_rw, s_age_test),
    }

    # 4. Single-run diagnostic: What if Gender WERE included directly in X?
    X_train_wg = X_train.copy()
    X_test_wg = X_test.copy()
    X_train_wg[SENSITIVE_PRIMARY] = s_gender_train
    X_test_wg[SENSITIVE_PRIMARY] = s_gender_test
    cat_with_gender = CATEGORICAL_PRE_ENROLLMENT + [SENSITIVE_PRIMARY]

    wg_base_pipe = build_pipeline(NUMERIC_PRE_ENROLLMENT, cat_with_gender)
    wg_base_pipe.fit(X_train_wg, y_train)
    wg_base_eval = evaluate_predictions(
        y_test, wg_base_pipe.predict(X_test_wg), s_gender_test, GENDER_LABELS
    )

    wg_rw_pipe = build_pipeline(NUMERIC_PRE_ENROLLMENT, cat_with_gender)
    wg_rw_pipe.fit(X_train_wg, y_train, clf__sample_weight=w_train)
    wg_rw_eval = evaluate_predictions(
        y_test, wg_rw_pipe.predict(X_test_wg), s_gender_test, GENDER_LABELS
    )

    results = {
        "config": {
            "random_state": RANDOM_STATE,
            "test_size": TEST_SIZE,
            "n_total": int(len(df)),
            "n_train": int(len(X_train)),
            "n_test": int(len(X_test)),
            "train_positive_rate": round(float(y_train.mean()), 6),
            "test_positive_rate": round(float(y_test.mean()), 6),
            "n_features_raw": len(feature_cols),
            "n_features_encoded": int(
                baseline_pipe.named_steps["prep"].transform(X_train[:1]).shape[1]
            ),
        },
        "reweighing_weights_train": cell_weights,
        "primary_gender_excluded": {
            "baseline": base_eval,
            "reweighed": rw_eval,
        },
        "secondary_audits_on_primary_predictions": secondary_audits,
        "diagnostic_gender_included": {
            "baseline": wg_base_eval,
            "reweighed": wg_rw_eval,
        },
    }

    RESULTS_PATH.write_text(json.dumps(results, indent=2), encoding="utf-8")

    print("=== AdilAI Phase 2 PoC Validation (UCI #697) ===")
    print(f"Total: {results['config']['n_total']} | Train: {results['config']['n_train']} | Test: {results['config']['n_test']}")
    print(f"Train Pos Rate: {results['config']['train_positive_rate']:.4f} | Test Pos Rate: {results['config']['test_positive_rate']:.4f}")
    print(f"Raw Features: {results['config']['n_features_raw']} | Encoded Features: {results['config']['n_features_encoded']}")
    print("\nTraining Reweighing Weights W(a, y):", cell_weights)

    print("\n--- Primary Pipeline (Gender Excluded from Predictors) ---")
    for name, res in [("Baseline", base_eval), ("Reweighed", rw_eval)]:
        ov = res["overall"]
        fa = res["fairness"]
        print(
            f"{name:10s} | Acc={ov['accuracy']:.4f} | BalAcc={ov['balanced_accuracy']:.4f} "
            f"| Prec={ov['precision']:.4f} | Rec={ov['recall']:.4f} | F1={ov['f1']:.4f} "
            f"| DPD={fa['demographic_parity_difference']:.4f} | EOD={fa['equalized_odds_difference']:.4f}"
        )
        for grp, vals in res["by_group"].items():
            print(
                f"   {grp:12s} (n={vals['count']}): SelRate={vals['selection_rate']:.4f}, "
                f"TPR={vals['tpr']:.4f}, FPR={vals['fpr']:.4f}, FNR={vals['fnr']:.4f}"
            )

    print("\n--- Diagnostic Comparison (Gender Included in Predictors) ---")
    for name, res in [("Base+Gen", wg_base_eval), ("RW+Gen", wg_rw_eval)]:
        ov = res["overall"]
        fa = res["fairness"]
        print(
            f"{name:10s} | Acc={ov['accuracy']:.4f} | BalAcc={ov['balanced_accuracy']:.4f} "
            f"| DPD={fa['demographic_parity_difference']:.4f} | EOD={fa['equalized_odds_difference']:.4f}"
        )

    print("\n--- Secondary Subgroup Audits (on Primary Pipeline Predictions) ---")
    for key in ["Displaced_baseline", "Displaced_reweighed", "AgeGroup_baseline", "AgeGroup_reweighed"]:
        fa = secondary_audits[key]["fairness"]
        print(f"{key:22s} | DPD={fa['demographic_parity_difference']:.4f} | EOD={fa['equalized_odds_difference']:.4f}")


if __name__ == "__main__":
    main()
