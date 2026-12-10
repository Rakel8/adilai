"""Logistic Regression pipeline construction, training, and coefficient inspection."""

from __future__ import annotations

from typing import Sequence

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from src.data_loader import (
    CATEGORICAL_PRE_ENROLLMENT,
    NUMERIC_PRE_ENROLLMENT,
    RANDOM_STATE,
)


class ModelTrainingError(RuntimeError):
    """Raised when model training or parameter validation fails."""


def build_logistic_pipeline(
    numeric_cols: Sequence[str] = NUMERIC_PRE_ENROLLMENT,
    categorical_cols: Sequence[str] = CATEGORICAL_PRE_ENROLLMENT,
    random_state: int = RANDOM_STATE,
    max_iter: int = 1000,
) -> Pipeline:
    """Build preprocessing + Logistic Regression pipeline (fit on training data only)."""
    preprocessor = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), list(numeric_cols)),
            (
                "cat",
                OneHotEncoder(handle_unknown="ignore", sparse_output=False),
                list(categorical_cols),
            ),
        ],
        remainder="drop",
    )
    clf = LogisticRegression(max_iter=max_iter, random_state=random_state)
    return Pipeline([("prep", preprocessor), ("clf", clf)])


def train_baseline_model(
    X_train: pd.DataFrame,
    y_train: pd.Series,
    numeric_cols: Sequence[str] = NUMERIC_PRE_ENROLLMENT,
    categorical_cols: Sequence[str] = CATEGORICAL_PRE_ENROLLMENT,
    random_state: int = RANDOM_STATE,
) -> Pipeline:
    """Fit unweighted baseline Logistic Regression strictly on training data."""
    if X_train.empty or len(y_train) == 0:
        raise ModelTrainingError("Data latih kosong; model baseline tidak dapat dilatih.")
    if pd.Series(y_train).nunique() < 2:
        raise ModelTrainingError("Target latih harus berisi dua kelas (0 dan 1).")

    try:
        pipe = build_logistic_pipeline(
            numeric_cols=numeric_cols,
            categorical_cols=categorical_cols,
            random_state=random_state,
        )
        pipe.fit(X_train, y_train)
        return pipe
    except Exception as exc:
        raise ModelTrainingError(f"Pelatihan model baseline gagal: {exc}") from exc


def train_reweighed_model(
    X_train: pd.DataFrame,
    y_train: pd.Series,
    sample_weight: np.ndarray,
    numeric_cols: Sequence[str] = NUMERIC_PRE_ENROLLMENT,
    categorical_cols: Sequence[str] = CATEGORICAL_PRE_ENROLLMENT,
    random_state: int = RANDOM_STATE,
) -> Pipeline:
    """Fit Reweighed Logistic Regression strictly on training data using sample_weight."""
    if X_train.empty or len(y_train) == 0:
        raise ModelTrainingError("Data latih kosong; model mitigasi tidak dapat dilatih.")
    weights = np.asarray(sample_weight, dtype=float)
    if len(weights) != len(y_train):
        raise ModelTrainingError(
            f"Panjang sample_weight ({len(weights)}) tidak sesuai dengan y_train ({len(y_train)})."
        )
    if not np.all(np.isfinite(weights)) or np.any(weights <= 0):
        raise ModelTrainingError("Semua nilai sample_weight harus berhingga dan positif (> 0).")

    try:
        pipe = build_logistic_pipeline(
            numeric_cols=numeric_cols,
            categorical_cols=categorical_cols,
            random_state=random_state,
        )
        pipe.fit(X_train, y_train, clf__sample_weight=weights)
        return pipe
    except Exception as exc:
        raise ModelTrainingError(f"Pelatihan model mitigasi Reweighing gagal: {exc}") from exc


def extract_top_coefficients(pipeline: Pipeline, top_n: int = 12) -> pd.DataFrame:
    """Extract top positive and negative Logistic Regression coefficients by magnitude."""
    prep: ColumnTransformer = pipeline.named_steps["prep"]
    clf: LogisticRegression = pipeline.named_steps["clf"]
    feature_names = prep.get_feature_names_out()
    coefs = clf.coef_.ravel()

    df_coef = pd.DataFrame(
        {
            "Fitur_Terkode": [name.replace("num__", "").replace("cat__", "") for name in feature_names],
            "Koefisien": coefs,
            "Magnitudo": np.abs(coefs),
        }
    )
    df_coef["Arah"] = np.where(
        df_coef["Koefisien"] >= 0,
        "Positif (Menaikkan Peluang Prediksi 1)",
        "Negatif (Menurunkan Peluang Prediksi 1)",
    )
    return (
        df_coef.sort_values("Magnitudo", ascending=False)
        .head(top_n)
        .sort_values("Koefisien", ascending=True)
        .reset_index(drop=True)
    )
