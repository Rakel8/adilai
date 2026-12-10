"""Dataset loading, schema validation, anti-leakage allowlist, and fixed splitting for AdilAI."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pandas as pd
from sklearn.model_selection import train_test_split

RANDOM_STATE = 42
TEST_SIZE = 0.20

ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_DATA_PATH = ROOT_DIR / "data" / "raw" / "uci_697.csv"

TARGET_COL = "Scholarship holder"
SENSITIVE_PRIMARY = "Gender"
SENSITIVE_SECONDARY = ("Displaced", "Age Group")

GENDER_LABELS: dict[int, str] = {0: "Perempuan (0)", 1: "Laki-laki (1)"}
DISPLACED_LABELS: dict[int, str] = {0: "Tidak Merantau (0)", 1: "Merantau / Displaced (1)"}

NUMERIC_PRE_ENROLLMENT: list[str] = [
    "Application order",
    "Previous qualification (grade)",
    "Admission grade",
    "Age at enrollment",
]

CATEGORICAL_PRE_ENROLLMENT: list[str] = [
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

FEATURE_ALLOWLIST: list[str] = NUMERIC_PRE_ENROLLMENT + CATEGORICAL_PRE_ENROLLMENT

EXCLUDED_COLUMNS_INFO: list[dict[str, str]] = [
    {
        "Kelompok Kolom": "Target",
        "Kolom": "Target (Dropout / Enrolled / Graduate)",
        "Alasan Pengecualian": (
            "Hasil akhir studi mahasiswa; jelas terjadi setelah penerimaan beasiswa "
            "(kebocoran target / post-enrollment outcome)."
        ),
    },
    {
        "Kelompok Kolom": "Performa Akademik Semester 1 & 2 (12 kolom)",
        "Kolom": "Curricular units 1st/2nd sem (credited, enrolled, evaluations, approved, grade, without evaluations)",
        "Alasan Pengecualian": (
            "Nilai dan beban SKS semester 1 dan 2 muncul setelah mahasiswa berkuliah "
            "(kebocoran pasca-pendaftaran)."
        ),
    },
    {
        "Kelompok Kolom": "Status Pembayaran Kuliah (2 kolom)",
        "Kolom": "Debtor, Tuition fees up to date",
        "Alasan Pengecualian": (
            "Status tunggakan dan ketepatan bayar SPP berpotensi tercampur (confounded) "
            "dengan kepemilikan beasiswa."
        ),
    },
    {
        "Kelompok Kolom": "Konteks Makroekonomi & Demografi Terkecuali (6 kolom)",
        "Kolom": "Unemployment rate, Inflation rate, GDP, Nacionality, International, Marital Status",
        "Alasan Pengecualian": (
            "Indikator makroekonomi kohort bukan ciri kelayakan individu; atribut "
            "demografi lain memiliki subkelompok sangat timpang/jarang (sparse)."
        ),
    },
    {
        "Kelompok Kolom": "Atribut Sensitif Utama (1 kolom)",
        "Kolom": "Gender",
        "Alasan Pengecualian": (
            "Dikeluarkan dari fitur input model utama agar tidak dipakai langsung dalam skor, "
            "tetapi tetap disimpan untuk audit bias dan pembobotan Reweighing."
        ),
    },
]

REQUIRED_RAW_COLUMNS: set[str] = (
    set(FEATURE_ALLOWLIST) | {TARGET_COL, SENSITIVE_PRIMARY}
)


class DatasetValidationError(ValueError):
    """Raised when the dataset file is missing, unreadable, or fails schema validation."""


@dataclass(frozen=True)
class SplitData:
    """Deterministic train/test split container preserving sensitive attributes."""

    X_train: pd.DataFrame
    X_test: pd.DataFrame
    y_train: pd.Series
    y_test: pd.Series
    s_gender_train: pd.Series
    s_gender_test: pd.Series
    s_displaced_train: pd.Series
    s_displaced_test: pd.Series
    s_age_train: pd.Series
    s_age_test: pd.Series


def derive_age_group(age_series: pd.Series) -> pd.Series:
    """Derive binary age group (<=20 vs >20) from Age at enrollment."""
    return (age_series > 20).map({False: "<=20", True: ">20"})


def load_dataset(path: Path | str = DEFAULT_DATA_PATH) -> pd.DataFrame:
    """Load UCI #697 CSV and validate required schema and binary target values."""
    csv_path = Path(path)
    if not csv_path.is_file():
        raise DatasetValidationError(
            f"Berkas dataset tidak ditemukan di: {csv_path}. "
            "Pastikan data/raw/uci_697.csv tersedia."
        )

    try:
        df = pd.read_csv(csv_path)
    except Exception as exc:
        raise DatasetValidationError(
            f"Gagal membaca berkas CSV '{csv_path}': {exc}"
        ) from exc

    if df.empty:
        raise DatasetValidationError("Dataset kosong (0 baris).")

    df.columns = [str(col).strip() for col in df.columns]

    missing_cols = sorted(REQUIRED_RAW_COLUMNS - set(df.columns))
    if missing_cols:
        raise DatasetValidationError(
            "Skema dataset tidak valid. Kolom wajib tidak ditemukan: "
            + ", ".join(missing_cols)
        )

    if df[list(REQUIRED_RAW_COLUMNS)].isna().any().any():
        raise DatasetValidationError(
            "Terdapat nilai kosong (NaN) pada kolom wajib dataset."
        )

    unique_targets = set(pd.to_numeric(df[TARGET_COL], errors="coerce").dropna().unique())
    if not unique_targets.issubset({0, 1}) or len(unique_targets) < 2:
        raise DatasetValidationError(
            f"Kolom target '{TARGET_COL}' harus biner {{0, 1}} dengan kedua kelas hadir. "
            f"Nilai ditemukan: {sorted(unique_targets)}"
        )

    return df


def prepare_split(
    df: pd.DataFrame,
    test_size: float = TEST_SIZE,
    random_state: int = RANDOM_STATE,
) -> SplitData:
    """Create the fixed stratified train/test split matching Phase 2 PoC settings."""
    missing_cols = sorted(REQUIRED_RAW_COLUMNS - set(df.columns))
    if missing_cols:
        raise DatasetValidationError(
            "DataFrame tidak memiliki kolom wajib: " + ", ".join(missing_cols)
        )

    X = df[FEATURE_ALLOWLIST].copy()
    y = df[TARGET_COL].astype(int)
    s_gender = df[SENSITIVE_PRIMARY].astype(int)
    s_displaced = df["Displaced"].astype(int)
    s_age_group = derive_age_group(df["Age at enrollment"])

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
        test_size=test_size,
        random_state=random_state,
        stratify=y,
    )

    return SplitData(
        X_train=X_train,
        X_test=X_test,
        y_train=y_train,
        y_test=y_test,
        s_gender_train=s_gender_train,
        s_gender_test=s_gender_test,
        s_displaced_train=s_disp_train,
        s_displaced_test=s_disp_test,
        s_age_train=s_age_train,
        s_age_test=s_age_test,
    )


def _subgroup_summary_table(
    series: pd.Series,
    y: pd.Series,
    labels: dict[Any, str] | None = None,
) -> pd.DataFrame:
    """Build descriptive subgroup count and historical scholarship rate table."""
    named = series.map(labels) if labels else series.astype(str)
    temp = pd.DataFrame({"Subkelompok": named, "Target": y.astype(int)})
    grouped = (
        temp.groupby("Subkelompok", sort=True)["Target"]
        .agg(
            Jumlah="count",
            Penerima_Historis="sum",
            Non_Penerima=lambda s: int((s == 0).sum()),
            Proporsi_Penerima_Historis="mean",
        )
        .reset_index()
    )
    grouped["Proporsi_Dataset"] = grouped["Jumlah"] / len(temp)
    return grouped


def summarize_dataset(df: pd.DataFrame) -> dict[str, Any]:
    """Compute descriptive summary statistics and subgroup tables from raw DataFrame."""
    y = df[TARGET_COL].astype(int)
    age_group = derive_age_group(df["Age at enrollment"])

    return {
        "n_rows": int(len(df)),
        "n_cols": int(df.shape[1]),
        "n_missing": int(df.isna().sum().sum()),
        "n_duplicates": int(df.duplicated().sum()),
        "n_positive": int((y == 1).sum()),
        "n_negative": int((y == 0).sum()),
        "positive_rate": float(y.mean()),
        "age_stats": {
            "min": float(df["Age at enrollment"].min()),
            "median": float(df["Age at enrollment"].median()),
            "mean": float(df["Age at enrollment"].mean()),
            "max": float(df["Age at enrollment"].max()),
        },
        "subgroups": {
            "Gender": _subgroup_summary_table(df["Gender"].astype(int), y, GENDER_LABELS),
            "Displaced": _subgroup_summary_table(
                df["Displaced"].astype(int), y, DISPLACED_LABELS
            ),
            "Age Group": _subgroup_summary_table(age_group, y),
        },
    }
