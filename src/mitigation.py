"""Kamiran & Calders (2012) Reweighing pre-processing mitigation."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd


@dataclass(frozen=True)
class ReweighingResult:
    """Container for computed training sample weights and cell-level multipliers."""

    weights: np.ndarray
    cell_weights: dict[str, float]
    cell_counts: dict[str, int]
    mean_weight: float


def compute_reweighing_weights(
    y_train: pd.Series | np.ndarray,
    sensitive_train: pd.Series | np.ndarray,
) -> ReweighingResult:
    """
    Compute Kamiran & Calders (2012) Reweighing sample weights strictly on training data:
        W(a, y) = P(A = a) * P(Y = y) / P(A = a, Y = y)

    Raises ValueError if inputs are empty, mismatched in length, contain fewer than
    two classes or sensitive groups, or contain an empty (a, y) intersection cell.
    """
    y_arr = np.asarray(y_train)
    s_arr = np.asarray(sensitive_train)

    if len(y_arr) == 0 or len(s_arr) == 0:
        raise ValueError("Data latih tidak boleh kosong saat menghitung bobot Reweighing.")
    if len(y_arr) != len(s_arr):
        raise ValueError(
            f"Panjang y_train ({len(y_arr)}) dan sensitive_train ({len(s_arr)}) harus sama."
        )

    unique_y = sorted(np.unique(y_arr).tolist())
    unique_s = sorted(np.unique(s_arr).tolist())

    if len(unique_y) < 2:
        raise ValueError(
            "Target data latih harus memiliki minimal dua kelas untuk menghitung Reweighing."
        )
    if len(unique_s) < 2:
        raise ValueError(
            "Atribut sensitif data latih harus memiliki minimal dua kelompok untuk Reweighing."
        )

    n = len(y_arr)
    weights = np.empty(n, dtype=float)
    cell_weights: dict[str, float] = {}
    cell_counts: dict[str, int] = {}

    for a in unique_s:
        mask_a = s_arr == a
        p_a = float(np.mean(mask_a))
        for y_val in unique_y:
            mask_y = y_arr == y_val
            p_y = float(np.mean(mask_y))
            mask_ay = mask_a & mask_y
            count_ay = int(np.sum(mask_ay))
            if count_ay == 0:
                raise ValueError(
                    f"Sel kombinasi (A={a}, Y={y_val}) kosong pada data latih; "
                    "bobot Reweighing tidak terdefinisi."
                )
            p_ay = count_ay / n
            w = (p_a * p_y) / p_ay
            weights[mask_ay] = w
            key = f"A={a}, Y={y_val}"
            cell_weights[key] = float(w)
            cell_counts[key] = count_ay

    return ReweighingResult(
        weights=weights,
        cell_weights=cell_weights,
        cell_counts=cell_counts,
        mean_weight=float(np.mean(weights)),
    )
