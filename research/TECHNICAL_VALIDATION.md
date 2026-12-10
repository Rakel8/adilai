# Technical Validation Report — AdilAI (Phase 2)

**Project:** AdilAI — Audit dan Mitigasi Bias Algoritma pada Layanan Akademik (Topic B)  
**PoC Script:** [`experiments/poc_validation.py`](../experiments/poc_validation.py)  
**Captured Results:** [`experiments/poc_results.json`](../experiments/poc_results.json)  
**Environment:** Windows, isolated virtual environment `.venv` (`Python 3.13.0`)  

---

## 1. Environment & Dependency Validation

An isolated virtual environment (`.venv`) was created without modifying the global Python installation. All packages installed from PyPI via pre-built wheels with zero compilation errors, and `python -m pip check` returned **`No broken requirements found.`**

| Package | Verified Version (`.venv`) | Role in AdilAI |
| :--- | :---: | :--- |
| `Python` | `3.13.0` | Runtime |
| `numpy` | `2.5.5` | Array math & Reweighing weight computation |
| `pandas` | `3.1.2` | Tabular loading & subgroup inspection |
| `scikit-learn` | `1.10.0` | `ColumnTransformer`, `StandardScaler`, `OneHotEncoder`, `LogisticRegression` |
| `fairlearn` | `0.15.0` | `MetricFrame`, `demographic_parity_difference`, `equalized_odds_difference` |
| `streamlit` | `1.68.0` | Local web dashboard (Phase 3) |
| `plotly` | `7.2.0` | Interactive fairness/metric charts (Phase 3) |
| `pytest` | `9.2.0` | Automated verification suite (Phase 3) |

Pinned dependency specification is saved at [`requirements.txt`](../requirements.txt). All required imports (`LogisticRegression`, `MetricFrame`, `demographic_parity_difference`, `equalized_odds_difference`, `streamlit`) passed cleanly.

---

## 2. Reproducible Experimental Setup

- **Split:** Fixed stratified `80 / 20` split (`random_state=42`):
  - Total rows: `4,424` (`24.84%` positive `Scholarship holder`)
  - Training set: `3,539` rows (`24.84%` positive: `0.248375`)
  - Untouched test set: `885` rows (`24.86%` positive: `0.248588`; `569` Female, `316` Male)
- **Preprocessing (fit strictly on `X_train`):**
  - `StandardScaler()` on `4` numeric pre-enrollment features
  - `OneHotEncoder(handle_unknown="ignore", sparse_output=False)` on `10` categorical pre-enrollment features (`14` raw features $\rightarrow$ `195` encoded columns)
  - Primary sensitive attribute (`Gender`) excluded from `X` in the primary pipeline.
- **Models Evaluated (No Test-Set Tuning):**
  1. **Baseline:** `LogisticRegression(max_iter=1000, random_state=42)`
  2. **Mitigated (Reweighing):** Identical `LogisticRegression(max_iter=1000, random_state=42)` fit with Kamiran & Calders (2012) sample weights $W(a, y) = \frac{P_{\text{train}}(A=a) \cdot P_{\text{train}}(Y=y)}{P_{\text{train}}(A=a, Y=y)}$ computed strictly on `(y_train, s_gender_train)`.

### Computed Training Reweighing Weights $W(a, y)$
| Cell `(Gender, Scholarship holder)` | Training Weight $W(a, y)$ | Intuition |
| :--- | :---: | :--- |
| `A=0 (Female), Y=0` | `1.073283` | Slightly up-weighted (Female non-recipients under-represented relative to independence) |
| `A=0 (Female), Y=1` | `0.828759` | Down-weighted (Female recipients over-represented historically) |
| `A=1 (Male), Y=0` | `0.887633` | Down-weighted (Male non-recipients over-represented historically) |
| `A=1 (Male), Y=1` | `1.620975` | Strongly up-weighted (Male recipients under-represented historically) |

---

## 3. Actual Test-Set Results (`n = 885`)

### 3.1 Primary Pipeline (`Gender` Excluded from Predictors)

| Metric | Baseline LogReg | Reweighed LogReg | Change (Reweighed vs. Baseline) |
| :--- | :---: | :---: | :---: |
| **Accuracy** | `0.7582` (`0.758192`) | `0.7503` (`0.750282`) | `-0.0079` |
| **Balanced Accuracy** | `0.5866` (`0.586637`) | `0.5631` (`0.563124`) | `-0.0235` |
| **Precision** | `0.5294` (`0.529412`) | `0.4941` (`0.494118`) | `-0.0353` |
| **Recall** | `0.2455` (`0.245455`) | `0.1909` (`0.190909`) | `-0.0545` |
| **F1 Score** | `0.3354` (`0.335404`) | `0.2754` (`0.275410`) | `-0.0600` |
| **Overall Selection Rate** | `0.1153` (`0.115254`) | `0.0960` (`0.096045`) | `-0.0192` |
| **Demographic Parity Difference (DPD)** | `0.1202` (`0.120198`) | `0.0805` (`0.080477`) | **`-0.0397` (-33.0%)** |
| **Equalized Odds Difference (EOD)** | `0.1857` (`0.185661`) | `0.1182` (`0.118245`) | **`-0.0674` (-36.3%)** |
| **Confusion Matrix (TN / FP / FN / TP)** | `617 / 48 / 166 / 54` | `622 / 43 / 178 / 42` | `-12 TP, +12 FN` |

### 3.2 `Gender` Subgroup Breakdown (Untouched Test Set)

| Model | Subgroup (`n`) | Selection Rate | TPR (Recall) | FPR | FNR | Accuracy |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Baseline** | `Female (0)` (`n=569`) | `0.1582` | `0.2809` | `0.1023` | `0.7191` | `0.7047` |
| **Baseline** | `Male (1)` (`n=316`) | `0.0380` | `0.0952` | `0.0292` | `0.9048` | `0.8544` |
| **Reweighed** | `Female (0)` (`n=569`) | `0.1248` | `0.2135` | `0.0844` | `0.7865` | `0.6960` |
| **Reweighed** | `Male (1)` (`n=316`) | `0.0443` | `0.0952` | `0.0365` | `0.9048` | `0.8481` |

### 3.3 Single-Run Diagnostic: `Gender` Included vs. Excluded
To verify whether removing `Gender` alone eliminates disparity ("fairness through unawareness"), a one-shot diagnostic comparison was run on the same split with `Gender` included in `X`:

| Pipeline Variant | Accuracy | Balanced Accuracy | Recall | DPD | EOD |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Baseline (`Gender` Included)** | `0.7616` | `0.6026` | `0.2864` | `0.1909` | `0.3245` |
| **Reweighed (`Gender` Included)** | `0.7480` | `0.5571` | `0.1773` | `0.0341` | `0.0457` |

### 3.4 Optional Secondary Subgroup Audits (on Primary Pipeline Predictions)
Read-only audit of the primary model predictions across `Displaced` (`486` Yes vs. `399` No) and `Age Group` (`523` `<=20` vs. `362` `>20`) on the same test set:

| Sensitive Attribute | Model | DPD | EOD | Subgroup Selection Rates |
| :--- | :--- | :---: | :---: | :--- |
| **Displaced** | Baseline | `0.0456` | `0.0518` | `Displaced (1)`: `0.1358` vs. `Not Displaced (0)`: `0.0902` |
| **Displaced** | Reweighed (on Gender) | `0.0152` | `0.0339` | `Displaced (1)`: `0.1029` vs. `Not Displaced (0)`: `0.0877` |
| **Age Group** | Baseline | `0.1576` | `0.2340` | `<=20`: `0.1797` vs. `>20`: `0.0221` |
| **Age Group** | Reweighed (on Gender) | `0.1345` | `0.1642` | `<=20`: `0.1511` vs. `>20`: `0.0166` |

---

## 4. Honest Interpretation, Unfavorable Findings & Trade-Offs

1. **Weak Overall Predictive Power & High False Negative Rate (Unfavorable Finding #1):**
   - With post-enrollment leakage columns excluded and no direct household income/need variables present, pre-enrollment Logistic Regression achieves **`75.82%` accuracy** (nearly identical to the `75.14%` majority-class baseline), **`58.66%` balanced accuracy**, and only **`24.55%` recall** (`166` of `220` historical scholarship holders are predicted negative; `FNR = 71.91%` Female, `90.48%` Male). While missing household income may contribute to this poor predictive performance, that causal explanation has not been empirically established. Also note that exact timing of pre-enrollment predictors relative to scholarship allocation is not fully established.
   - **Implication:** This demonstrates empirically that a pre-enrollment classifier on UCI #697 is **unsuitable as an automated scholarship selector** and strictly supports its framing as an educational auditing prototype.
2. **"Fairness Through Unawareness" Fails to Eliminate Disparity:**
   - Excluding `Gender` from predictors lowers `DPD` (`0.1909 -> 0.1202`) and `EOD` (`0.3245 -> 0.1857`) compared to including `Gender`, **but substantial disparity remains**. While features such as `Course` and parental background may act as proxies for `Gender`, specific proxy mechanisms have not been empirically demonstrated.
3. **Reweighing Partially Reduces Disparity via "Leveling Down" (Unfavorable Finding #2):**
   - In the primary pipeline (`Gender` excluded), Reweighing reduces `DPD` by **`33.0%`** (`0.1202 -> 0.0805`) and `EOD` by **`36.3%`** (`0.1857 -> 0.1182`). Lower DPD and EOD do **not** necessarily imply substantively fairer outcomes.
   - Specifically, this reduction comes with an explicit performance cost (**Accuracy** `-0.0079`, **Balanced Accuracy** `-0.0235`, **Recall** `0.2455 -> 0.1909`, `12` fewer true positives) and exhibits **leveling down**: disparity narrowed primarily because Female selection rate (`0.1582 -> 0.1248`) and Female TPR (`0.2809 -> 0.2135`) dropped, whereas Male TPR remained unchanged (`0.0952`) and Male selection rate rose slightly (`0.0380 -> 0.0443`).
   - Additionally, residual disparity (`DPD = 0.0805`, `EOD = 0.1182`) persists because Reweighing adjusts sample weights on `(Gender, y)` while `Gender` itself is absent from `X`. (In the diagnostic run where `Gender` is in `X`, Reweighing drops `DPD` to `0.0341` and `EOD` to `0.0457`, though recall falls further to `0.1773`.)
4. **Secondary Subgroup Observations:**
   - `Displaced` shows low baseline disparity (`DPD = 0.0456`, `EOD = 0.0518`), whereas `Age Group` (`<=20` vs `>20`) shows large baseline disparity (`DPD = 0.1576`, `EOD = 0.2340`) because older enrollees rarely held historical scholarships (`14.42%` vs `32.50%`).

---

## 5. Decision on `ExponentiatedGradient` & Simplest Justified Next Step

- **Recommendation:** **Keep `ExponentiatedGradient` deferred for the Phase 3 MVP**, and retain **Baseline vs. Reweighing** as the core comparison—optionally exposing `class_weight="balanced"` as a diagnostic awareness toggle or keeping the scope strictly to unweighted vs. Reweighed Logistic Regression.
- **Justification:**
  1. Reweighing already demonstrates a clear, transparent, reproducible pre-processing reduction in both `DPD` (`-33.0%`) and `EOD` (`-36.3%`) while cleanly surfacing the real-world **fairness–recall trade-off** and **leveling-down phenomenon**—ideal material for the IEEE scientific paper and viva defense.
  2. The core bottleneck (`Recall = 0.2455`, `Balanced Accuracy = 0.5866`) stems from missing household-income features in UCI #697 and class imbalance, which `ExponentiatedGradient` cannot resolve (and would likely exacerbate by forcing stricter parity at even lower recall, while introducing randomized mixture complexity).
  3. Deferring `ExponentiatedGradient` avoids unnecessary complexity in the Indonesian Streamlit prototype unless the project owner specifically wants an in-processing comparator added later for IEEE paper breadth.

---

## 6. Islamic Ethical Reflection on Observed Results

- **Al-'Adl (QS. 16:90; QS. 4:135; QS. 5:8):** Equalized Odds disparity (`EOD = 0.1857` baseline $\rightarrow$ `0.1182` reweighed) shows that equally situated historical scholarship holders had markedly unequal recall (`TPR`: `0.2809` Female vs. `0.0952` Male). Audit visibility exposes this gap rather than hiding behind aggregate `75.82%` accuracy.
- **Al-Musawah (QS. 49:13; *Sahih Muslim* no. 2564c):** Even after stripping `Gender` from inputs, disparity persists (`DPD = 0.1202`), showing that blinding a model to demographic columns is insufficient to eliminate unequal outcomes.
- **Hifz al-Mal (QS. 59:7; Al-Ghazali *Al-Mustasfa*; Al-Shatibi *Al-Muwafaqat*):** High false negative rates (`71.91%–90.48%` of historical scholarship holders missed) demonstrate how deploying an under-informed model could obstruct educational financial support for deserving students, while leveling-down mitigation reduces Female recall without improving Male recall.
- **La Dharar wa la Dhirar (An-Nawawi Hadith 32; *Majallat* Art. 20 *Al-dararu yuzal*):** Because balanced accuracy is `0.56–0.59` and recall is `<0.25`, automated rejection would inflict concrete harm. Therefore, the dashboard must display prominent reliability warnings and frame itself strictly as an **educational decision-support and auditing prototype**.
- **Amanah & Al-Shidq (QS. 4:58; Assignment Sec. 7.1):** Reporting unfavorable metrics (`Recall = 0.1909`, leveling-down behavior, and residual `EOD = 0.1182`) honestly without test-set tuning embodies scientific truthfulness. Fairness metrics are **analytical indicators**, never definitive Sharia compliance certification.
