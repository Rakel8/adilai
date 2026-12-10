# Dataset Validation Report — AdilAI (UCI #697)

**Project:** AdilAI — Audit dan Mitigasi Bias Algoritma pada Layanan Akademik (Topic B)  
**Dataset:** *Predict Students' Dropout and Academic Success* (UCI ML Repository ID: `697`)  
**Validation Date:** 2026-12-10  

---

## 1. Provenance, Attribution, License & File Integrity

- **Authoritative Source URL:** https://archive.ics.uci.edu/static/public/697/data.csv  
- **UCI Repository Page:** https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success  
- **Citation:** Realinho, V., Machado, J., Baptista, L., & Martins, M. V. (2022). *Predict Students' Dropout and Academic Success*. UCI Machine Learning Repository (Polytechnic Institute of Portalegre, Portugal).  
- **License:** Creative Commons Attribution 4.0 International (`CC BY 4.0`)  
- **Local Path:** [`data/raw/uci_697.csv`](../data/raw/uci_697.csv)  
- **Verified File Size:** `495,642` bytes  
- **Verified SHA-256:** `a1b1a6531bbb93a5c7fdf0093b47172776652a4ffb12342fb79655c85b74801b`  
- **Format & Encoding:** Comma-separated (`,`) UTF-8 CSV.  

---

## 2. Critical Framing & Methodological Correction

- **`Scholarship holder` is historical scholarship status, NOT objectively verified eligibility.** The binary label (`1` = held a scholarship, `0` = did not hold a scholarship) reflects past institutional/government aid allocation outcomes recorded at Polytechnic Institute of Portalegre.
- **Scope of Model Audit:** AdilAI trains a Logistic Regression classifier to reproduce historical `Scholarship holder` allocation patterns from pre-enrollment data and audits whether that learned model exhibits disparate behavior across demographic subgroups.
- **What This Does NOT Claim:**
  - It does **not** determine genuine student financial need or merit eligibility.
  - It does **not** prove unlawful historical discrimination (the dataset lacks direct numeric household income, so disparities may partly reflect unmeasured means-testing or course composition).
  - Mitigating disparities does **not** guarantee fairness in real-world deployment.

---

## 3. Verified Schema & Data Quality

Inspection of [`data/raw/uci_697.csv`](../data/raw/uci_697.csv) using Python `3.13.0` + `pandas 3.1.2` verified:

- **Row Count:** `4,424` student records
- **Column Count:** `37` columns (`36` predictors/attributes + `1` outcome `Target`)
- **Missing Values:** `0` nulls across all `37` columns
- **Duplicate Rows:** `0` exact duplicate rows
- **Data Types:** `31` integer (`int64`), `5` floating-point (`float64`), `1` string (`Target`)
- **Exact Raw Column Naming Notes:**
  - Column 1 uses title case: `'Marital Status'` (not `'Marital status'`).
  - Column 8 uses the Portuguese spelling `'Nacionality'`.
  - All 37 headers are comma-delimited with no trailing tab characters in this CSV export.

---

## 4. Target Variable & Sensitive Attribute Distributions

### 4.1 Target Variable (`Scholarship holder`)
| Value | Meaning | Count | Share |
| :---: | :--- | ---: | ---: |
| `0` | Non-scholarship holder (historical) | `3,325` | `75.16%` (`0.751582`) |
| `1` | Scholarship holder (historical) | `1,099` | `24.84%` (`0.248418`) |
| **Total** | | **`4,424`** | **`100.00%`** |

*(Reference only: `Target` column counts are `Graduate`: `2,209`, `Dropout`: `1,421`, `Enrolled`: `794`.)*

### 4.2 Primary Sensitive Attribute (`Gender`)
Per UCI #697 documentation, `Gender` is encoded as `0` = Female and `1` = Male:

| Subgroup | Non-Scholarship (`0`) | Scholarship (`1`) | Total (`n`) | Share of Dataset | Historical Scholarship Rate |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `Female (0)` | `2,001` | `867` | `2,868` | `64.83%` | `30.23%` (`0.302301`) |
| `Male (1)` | `1,324` | `232` | `1,556` | `35.17%` | `14.91%` (`0.149100`) |
| **Total** | **`3,325`** | **`1,099`** | **`4,424`** | **`100.00%`** | **`24.84%`** |

**Subgroup Adequacy Assessment:** Both subgroups are large (`2,868` and `1,556`), with `867` and `232` positive cases respectively—adequate for **descriptive** fairness analysis, though this does not establish statistical stability across finer intersections. Note the raw historical rate gap of `15.32` percentage points (`0.3023 - 0.1491`).

### 4.3 Optional Secondary Sensitive Attributes (`Displaced` & `Age Group`)

1. **`Displaced`** (`0` = No, `1` = Yes — moving away from home district to attend):

| Subgroup | Non-Scholarship (`0`) | Scholarship (`1`) | Total (`n`) | Share | Historical Scholarship Rate |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `Not Displaced (0)` | `1,571` | `427` | `1,998` | `45.16%` | `21.37%` (`0.213714`) |
| `Displaced (1)` | `1,754` | `672` | `2,426` | `54.84%` | `27.70%` (`0.276999`) |

2. **`Age Group`** (derived from `Age at enrollment`: min `17`, Q1 `19`, median `20`, mean `23.27`, Q3 `25`, max `70`; split at the sample median `<=20` vs `>20`):

| Subgroup | Non-Scholarship (`0`) | Scholarship (`1`) | Total (`n`) | Share | Historical Scholarship Rate |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `<=20` | `1,722` | `829` | `2,551` | `57.66%` | `32.50%` (`0.324971`) |
| `>20` | `1,603` | `270` | `1,873` | `42.34%` | `14.42%` (`0.144154`) |

**Subgroup Adequacy Assessment:** Both `Displaced` (`1,998` vs. `2,426`) and `Age Group` (`2,551` vs. `1,873`) have adequate subgroup sizes (`>= 270` positive instances per subgroup) for **descriptive** secondary analyses (not establishing statistical stability).

### 4.4 Sparse Attributes Excluded from Auditing
- **`International`:** Only `110` international students (`19` positive) vs. `4,314` domestic (`2.49%` vs. `97.51%`).
- **`Marital Status`:** Severely skewed (`1`: `3,919`; `2`: `379`; `4`: `91`; `5`: `25`; `6`: `6`; `3`: `4`).
- **`Educational special needs`:** Only `51` positive cases (`17` scholarship holders) vs. `4,373`.

---

## 5. Pre-Enrollment Feature Selection & Leakage Exclusion

To avoid predicting historical scholarship status from obvious post-enrollment outcomes or confounded tuition variables, all `37` columns are explicitly partitioned as follows *(caveat: while obvious post-enrollment leakage is excluded, exact feature timing relative to scholarship allocation in the source dataset is not fully established)*:

| Role | Columns (Count) | Justification |
| :--- | :--- | :--- |
| **Target (`y`)** | `Scholarship holder` (`1`) | Historical scholarship recipient status (`0`/`1`). |
| **Primary Sensitive Attribute (`A`)** | `Gender` (`1`) | Excluded from `X` in the primary classifier; retained for fairness auditing and Kamiran–Calders Reweighing. |
| **Numeric Pre-Enrollment Predictors (`X_num`)** | `Application order`, `Previous qualification (grade)`, `Admission grade`, `Age at enrollment` (`4`) | Recorded at application/enrollment prior to first-year academic progression (`Age at enrollment` also supports optional `Age Group` secondary audit). |
| **Categorical Pre-Enrollment Predictors (`X_cat`)** | `Application mode`, `Course`, `Daytime/evening attendance`, `Previous qualification`, `Mother's qualification`, `Father's qualification`, `Mother's occupation`, `Father's occupation`, `Educational special needs`, `Displaced` (`10`) | Application choices, prior education type, and parental socioeconomic/educational background known at enrollment (`Displaced` also supports optional secondary audit). |
| **Excluded — Post-Enrollment Academic Leakage** | All 12 `Curricular units 1st sem (...)` and `Curricular units 2nd sem (...)` columns, `Target` (`13`) | Measured after enrollment/graduation; unavailable before initial scholarship allocation. |
| **Excluded — Post-Enrollment Financial Confounders** | `Debtor`, `Tuition fees up to date` (`2`) | Directly affected by whether a student already holds a scholarship covering tuition. |
| **Excluded — Macro / Protected Non-Predictors** | `Unemployment rate`, `Inflation rate`, `GDP`, `Nacionality`, `International`, `Marital Status` (`6`) | Regional macroeconomic cohort indicators (not applicant eligibility traits) or sparse protected demographics. |
