"""Performance and computational fairness auditing (Demographic Parity & Equalized Odds)."""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd
from fairlearn.metrics import (
    demographic_parity_difference,
    equalized_odds_difference,
)
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    confusion_matrix,
)


def _safe_rate(numerator: int, denominator: int) -> float | None:
    """Return numerator / denominator, or None when denominator is zero (never substitute 0)."""
    if denominator == 0:
        return None
    return float(numerator / denominator)


def evaluate_model(
    y_true: pd.Series | np.ndarray,
    y_pred: pd.Series | np.ndarray,
    sensitive_features: pd.Series | np.ndarray,
    group_labels: dict[Any, str] | None = None,
) -> dict[str, Any]:
    """
    Evaluate classification performance and fairness metrics without silently
    substituting 0.0 for undefined subgroup or fairness quantities.
    """
    y_t = np.asarray(y_true)
    y_p = np.asarray(y_pred)

    if len(y_t) == 0 or len(y_p) == 0:
        raise ValueError("Data evaluasi tidak boleh kosong.")
    if not (len(y_t) == len(y_p) == len(sensitive_features)):
        raise ValueError("Panjang y_true, y_pred, dan sensitive_features harus sama.")

    s_series = pd.Series(sensitive_features).reset_index(drop=True)
    if group_labels:
        s_named = s_series.map(lambda v: group_labels.get(v, str(v)))
    else:
        s_named = s_series.astype(str)

    if s_named.isna().any():
        raise ValueError("Terdapat nilai kosong pada atribut sensitif saat evaluasi.")

    y_t_int = y_t.astype(int)
    y_p_int = y_p.astype(int)
    if not set(np.unique(y_t_int)).issubset({0, 1}) or not set(np.unique(y_p_int)).issubset({0, 1}):
        raise ValueError("Nilai y_true dan y_pred harus biner {0, 1}.")

    tn, fp, fn, tp = (int(v) for v in confusion_matrix(y_t_int, y_p_int, labels=[0, 1]).ravel())

    precision = _safe_rate(tp, tp + fp)
    recall = _safe_rate(tp, tp + fn)
    if precision is not None and recall is not None and (precision + recall) > 0:
        f1: float | None = float(2 * precision * recall / (precision + recall))
    elif precision is not None and recall is not None:
        f1 = 0.0
    else:
        f1 = None

    balanced_acc: float | None = (
        float(balanced_accuracy_score(y_t_int, y_p_int))
        if len(np.unique(y_t_int)) >= 2
        else None
    )

    undefined_metrics: dict[str, str] = {}
    if precision is None:
        undefined_metrics["precision"] = "Tidak ada prediksi positif (TP + FP = 0)."
    if recall is None:
        undefined_metrics["recall"] = "Tidak ada label positif aktual (TP + FN = 0)."
    if f1 is None:
        undefined_metrics["f1"] = "Precision atau Recall tidak terdefinisi."
    if balanced_acc is None:
        undefined_metrics["balanced_accuracy"] = "Hanya terdapat satu kelas aktual pada data uji."

    by_group: dict[str, dict[str, float | int | None]] = {}
    s_arr = s_named.to_numpy()
    unique_groups = sorted(pd.unique(s_named).tolist())

    all_groups_have_both_classes = len(unique_groups) >= 2
    for grp in unique_groups:
        mask = s_arr == grp
        yt_g = y_t_int[mask]
        yp_g = y_p_int[mask]
        tn_g, fp_g, fn_g, tp_g = (
            int(v) for v in confusion_matrix(yt_g, yp_g, labels=[0, 1]).ravel()
        )
        n_pos = tp_g + fn_g
        n_neg = tn_g + fp_g
        if n_pos == 0 or n_neg == 0:
            all_groups_have_both_classes = False

        tpr_g = _safe_rate(tp_g, n_pos)
        fpr_g = _safe_rate(fp_g, n_neg)
        fnr_g = _safe_rate(fn_g, n_pos)
        if tpr_g is None:
            undefined_metrics[f"tpr[{grp}]"] = f"Subkelompok '{grp}' tidak memiliki sampel positif (Y=1)."
        if fpr_g is None:
            undefined_metrics[f"fpr[{grp}]"] = f"Subkelompok '{grp}' tidak memiliki sampel negatif (Y=0)."

        by_group[str(grp)] = {
            "count": int(len(yt_g)),
            "n_pos": int(n_pos),
            "n_neg": int(n_neg),
            "selection_rate": float(np.mean(yp_g)),
            "tpr": tpr_g,
            "fpr": fpr_g,
            "fnr": fnr_g,
            "accuracy": float(accuracy_score(yt_g, yp_g)),
        }

    if len(unique_groups) >= 2:
        dpd: float | None = float(
            demographic_parity_difference(y_t_int, y_p_int, sensitive_features=s_arr)
        )
    else:
        dpd = None
        undefined_metrics["demographic_parity_difference"] = (
            "Dibutuhkan minimal dua subkelompok untuk menghitung DPD."
        )

    if all_groups_have_both_classes:
        eod: float | None = float(
            equalized_odds_difference(y_t_int, y_p_int, sensitive_features=s_arr)
        )
    else:
        eod = None
        undefined_metrics["equalized_odds_difference"] = (
            "EOD tidak terdefinisi karena minimal satu subkelompok hanya memiliki satu kelas aktual (Y=0 atau Y=1 kosong)."
        )

    return {
        "overall": {
            "accuracy": float(accuracy_score(y_t_int, y_p_int)),
            "balanced_accuracy": balanced_acc,
            "precision": precision,
            "recall": recall,
            "f1": f1,
            "selection_rate": float(np.mean(y_p_int)),
            "confusion_matrix": {"tn": tn, "fp": fp, "fn": fn, "tp": tp},
        },
        "fairness": {
            "demographic_parity_difference": dpd,
            "equalized_odds_difference": eod,
        },
        "by_group": by_group,
        "undefined_metrics": undefined_metrics,
    }


def _diff_opt(after: float | None, before: float | None) -> float | None:
    if after is None or before is None:
        return None
    return float(after - before)


def compare_audits(
    baseline_eval: dict[str, Any],
    mitigated_eval: dict[str, Any],
) -> dict[str, Any]:
    """Compare baseline vs. mitigated audit results and check for leveling-down behavior."""
    b_ov = baseline_eval["overall"]
    m_ov = mitigated_eval["overall"]
    b_fa = baseline_eval["fairness"]
    m_fa = mitigated_eval["fairness"]

    dpd_delta = _diff_opt(
        m_fa["demographic_parity_difference"], b_fa["demographic_parity_difference"]
    )
    eod_delta = _diff_opt(
        m_fa["equalized_odds_difference"], b_fa["equalized_odds_difference"]
    )

    # Detect leveling-down: disparity reduced while a higher-TPR group lost TPR
    # and the lowest-TPR group did not gain TPR.
    b_groups = baseline_eval["by_group"]
    m_groups = mitigated_eval["by_group"]
    shared_groups = [
        g
        for g in b_groups
        if g in m_groups
        and b_groups[g]["tpr"] is not None
        and m_groups[g]["tpr"] is not None
    ]

    leveling_down_detected = False
    leveling_down_details: dict[str, Any] = {}
    if len(shared_groups) >= 2 and (
        (dpd_delta is not None and dpd_delta < 0)
        or (eod_delta is not None and eod_delta < 0)
    ):
        lowest_grp = min(shared_groups, key=lambda g: float(b_groups[g]["tpr"]))
        highest_grp = max(shared_groups, key=lambda g: float(b_groups[g]["tpr"]))
        low_tpr_delta = float(m_groups[lowest_grp]["tpr"]) - float(b_groups[lowest_grp]["tpr"])
        high_tpr_delta = float(m_groups[highest_grp]["tpr"]) - float(b_groups[highest_grp]["tpr"])
        if low_tpr_delta <= 1e-9 and high_tpr_delta < -1e-6:
            leveling_down_detected = True
            leveling_down_details = {
                "lowest_tpr_group": lowest_grp,
                "lowest_tpr_before": float(b_groups[lowest_grp]["tpr"]),
                "lowest_tpr_after": float(m_groups[lowest_grp]["tpr"]),
                "highest_tpr_group": highest_grp,
                "highest_tpr_before": float(b_groups[highest_grp]["tpr"]),
                "highest_tpr_after": float(m_groups[highest_grp]["tpr"]),
            }

    return {
        "deltas": {
            "accuracy": _diff_opt(m_ov["accuracy"], b_ov["accuracy"]),
            "balanced_accuracy": _diff_opt(m_ov["balanced_accuracy"], b_ov["balanced_accuracy"]),
            "recall": _diff_opt(m_ov["recall"], b_ov["recall"]),
            "f1": _diff_opt(m_ov["f1"], b_ov["f1"]),
            "demographic_parity_difference": dpd_delta,
            "equalized_odds_difference": eod_delta,
        },
        "leveling_down_detected": leveling_down_detected,
        "leveling_down_details": leveling_down_details,
    }


def subgroup_dict_to_dataframe(by_group: dict[str, dict[str, Any]]) -> pd.DataFrame:
    """Convert subgroup metrics dictionary to a display DataFrame preserving None values."""
    rows = []
    for grp, vals in by_group.items():
        rows.append(
            {
                "Subkelompok": grp,
                "Jumlah (n)": vals["count"],
                "Positif Historis (Y=1)": vals["n_pos"],
                "Negatif Historis (Y=0)": vals["n_neg"],
                "Selection Rate": vals["selection_rate"],
                "TPR (Recall)": vals["tpr"],
                "FPR": vals["fpr"],
                "FNR": vals["fnr"],
                "Accuracy": vals["accuracy"],
            }
        )
    return pd.DataFrame(rows)
