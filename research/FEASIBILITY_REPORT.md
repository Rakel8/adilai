# Phase 1 — Project Feasibility Research Report

**Course:** ICT dan Islam (Program Studi Teknik Informatika, Semester Ganjil / Genap TA 2026/2027)  
**Selected Topic:** Topic B — *Sistem Audit dan Mitigasi Bias Algoritma pada Layanan Finansial / Akademik*  
**Case Study:** Student Scholarship Eligibility Auditing & Mitigation  
**Status:** Phase 1 Historical Feasibility Report (*Selected recommendations superseded by approved Phase 2/3 scope — see note below*)  

> **Phase 2/3 Scope Supersession Note:** Following Phase 2 review and Phase 3 authorization for **AdilAI**, the following Phase 1 exploratory proposals are **superseded**: (1) **Random Forest** (excluded; Logistic Regression only); (2) **Controlled Synthetic Simulator UI** & **What-If Individual Eligibility Tester** (excluded); (3) **`ExponentiatedGradient`** (deferred); (4) numerical **Sharia Ethical Compliance Gate** (replaced by heuristic metric-driven observations/warnings without numerical certification); and (5) hadith references tightened to primary verified collections (`HR. Muslim no. 2564c` and `Hadis ke-32 Al-Arba'in an-Nawawiyyah`) without external chain-grading claims. See [`planning/PROJECT_PLAN.md`](../planning/PROJECT_PLAN.md) for the final approved scope.

---

## Executive Summary

> **Workspace & Environment Note (Verified):** The official assignment document [`references/Panduan_Tugas_Besar_ICT_dan_Islam.docx`](../references/Panduan_Tugas_Besar_ICT_dan_Islam.docx) was initially found at the workspace root during Phase 1 and moved into `references/` in Phase 2. The local Windows environment runs **Python 3.13.0**.

To satisfy Topic B with high technical reliability, academic rigor, and explicit Islamic ethical integration—without unnecessary engineering bloat—the recommended technical direction is:

- **Primary Dataset:** **UCI *Predict Students' Dropout and Academic Success*** (Dataset ID 697; Realinho et al., 2022; CC BY 4.0; 4,424 student records, 36 attributes). It is a real higher-education dataset containing a real binary `Scholarship holder` attribute (~24.8% positive) alongside demographic and socioeconomic features (`Gender`, `Displaced`, `Marital status`, `Age at enrollment`, `International`, parental occupation/qualification). An explicitly labeled **Controlled Synthetic Scholarship Simulator** (e.g., modeled after means-tested aid such as KIP-Kuliah with GPA, household income, dependents, gender, and urban/rural region) is recommended solely as a **secondary scenario-testing fallback**.
- **Core Stack:** **Python 3.13 + `scikit-learn` + `Fairlearn (>=0.15.0)` + `pandas`/`numpy`/`plotly` + `Streamlit`**. Both `Fairlearn` (starting v0.15.0) and `Streamlit` officially support Python 3.13. **`AIF360` is not recommended** due to documented Windows + Python 3.13 dependency friction (C++ build requirements for `cvxpy`/`ecos`/`scs` and `numpy`/`scikit-learn` version conflicts).
- **Models & Mitigation:** **Logistic Regression** (primary interpretable baseline) and **Random Forest** (secondary non-linear comparator), audited via **Demographic Parity** and **Equalized Odds**. Bias mitigation combines a transparent custom **Reweighing** pre-processing transformer (Kamiran & Calders, 2012, ~20 lines of NumPy using `sample_weight`, plus optional Fairlearn `CorrelationRemover`) with Fairlearn **`ExponentiatedGradient`** in-processing (Agarwal et al., 2018).
- **Islamic Ethical Integration:** A dedicated programmatic compliance engine (`src/islamic_ethics.py`) directly embedded in the codebase and UI to operationalize *Al-'Adl* (Justice), *Al-Musawah* (Equality), *Hifz al-Mal* (Protection & Just Circulation of Wealth), *La Dharar wa la Dhirar* / *Dar' al-Mafasid* (Prevention of Harm), and *Amanah* / *Al-Shidq* (Trustworthiness & Scientific Honesty), backed by verifiable primary sources.

---

## 1. Assignment Requirements Analysis

All requirements below are **verified findings** extracted directly from [`references/Panduan_Tugas_Besar_ICT_dan_Islam.docx`](../references/Panduan_Tugas_Besar_ICT_dan_Islam.docx).

### 1.1 Team Composition & Milestones
- **Team Size & Roles (Section 2.1):** 3 to 4 students with 4 defined roles:
  1. *Project Leader & Sharia Compliance Analyst*
  2. *Lead Software Engineer / AI Developer*
  3. *Data Engineer & Quality Assurance*
  4. *UI/UX & Technical Writer*
- **Milestones (Section 4):**
  - **Milestone 1 (Week 9):** Project Proposal (*Proposal Proyek*) — background, problem statement, system architecture, dataset design, and Sharia foundations.
  - **Milestone 2 (Week 12):** Progress Review & Technical Demonstration — core module demo, initial testing pipeline, and Sharia ethics compliance evaluation.
  - **Milestone 3 (Week 15):** Final Submission & *Gelar Karya* — final repository, scientific report, and live defense/demo before examiners.

### 1.2 Topic B Technical & Sharia Specification (Section 3.2)
- **Domain:** Algorithmic bias auditing and mitigation on financial or academic services (*layanan finansial / akademik*).
- **Mandatory Technical Scope:** Audit a classification algorithm using computational fairness metrics (**Demographic Parity** and **Equalized Odds**), followed by bias mitigation via **pre-processing / in-processing** debiasing algorithms.
- **Maqashid & Ethical Correlation:** Connect system behavior to distributive justice (**Al-'Adl**), equality (**Al-Musawah**), **Hifz al-Mal**, and prevention of harm (**la dharar wa la dhirar**). Section 2.3 requires all functional software components to map logically to Islamic legal foundations (Qur'an, thematic Hadith, *qawaid fiqhiyyah*, or authoritative fatwas).

### 1.3 Mandatory Deliverables & Integrity Rules (Sections 2.2, 5, & 7)
1. **Working Prototype:** Functional application running without runtime errors.
2. **Public/Campus Source Code Repository (GitHub/GitLab):** Complete source code, `README` installation instructions, dependency architecture, and API/module documentation.
3. **Scientific Report (8–12 pages):** Structured in **IEEE / scientific proceedings format**, covering computational methodology, mathematical/functional evaluation, and reflective Islamic ethics analysis.
4. **Presentation & Demonstration Video:** **7–10 minutes** duration, minimum **1080p** resolution, covering problem background, system walkthrough, testing results, and closing.
5. **Academic Integrity & AI Transparency (Section 7):**
   - *Al-Shidq* (Section 7.1): Strictly prohibits code plagiarism, **fabricated evaluation/test results**, and **fabricated Qur'an or Hadith citations**.
   - AI Assistant Declaration (Section 7.2): Generative AI is permitted as an aid, provided a **Contribution & Transparency Declaration** is included.
   - Sanction (Section 7.3): Integrity violations result in a **grade E** for all group members.

### 1.4 Assessment Rubric Breakdown (Section 6)

| Assessment Dimension | Weight | Target Success Criteria ("Sangat Memuaskan" / Top Tier) |
| :--- | :---: | :--- |
| **Functionality & Technical Quality** | **35%** | Prototype runs without runtime errors; clean, modern software structure; robust and well-documented architecture. |
| **Ethics & Sharia Integration** | **30%** | *Maqashid Syariah* and bias mitigation are **explicitly designed inside the program code**, supported by valid Qur'an and Hadith analysis. |
| **Documentation & Scientific Report** | **20%** | Follows IEEE/proceedings format (8–12 pp.); coherent academic prose; presents architecture diagrams and precise performance evaluations. |
| **Presentation & Academic Response** | **15%** | Comprehensive pitch, clear and professional 1080p demo video, and strong defense of architectural & ethical choices during Q&A. |

### 1.5 Mandatory vs. Optional Requirements

| Category | Mandatory Requirements (Assignment & Rubric) | Optional / Nice-to-Have Enhancements |
| :--- | :--- | :--- |
| **Core ML & Fairness** | Binary/classification task in financial or academic domain; Demographic Parity & Equalized Odds metrics; pre-processing and/or in-processing debiasing. | Multiple classifier comparison (e.g., Logistic Regression + Random Forest); deterministic `GridSearch` alongside `ExponentiatedGradient`; `CorrelationRemover` toggle. |
| **Prototype & UI** | Error-free working prototype demonstrating audit + mitigation flow. | Interactive Streamlit dashboard with What-If / Counterfactual applicant testing and downloadable Markdown/CSV audit reports. |
| **Sharia Integration** | Explicit code-level implementation of *Al-'Adl*, *Al-Musawah*, *Hifz al-Mal*, and *la dharar wa la dhirar* + valid primary citations. | Automated Sharia Ethical Compliance Gate + Human-in-the-Loop review queue for borderline/disadvantaged rejections. |
| **Testing & Docs** | Public/campus repo, README, dependency spec, module docs, 8–12 pp. IEEE paper, 7–10 min 1080p demo video, AI transparency sheet. | Automated `pytest` unit/fairness sanity suite; synthetic KIP-Kuliah-style scenario simulator for sensitivity demonstrations. |

---

## 2. Dataset Feasibility Analysis

### 2.1 Public Scholarship Dataset Landscape (Verified Finding)
Globally standardized, plug-and-play public benchmarks explicitly labeled as "scholarship eligibility datasets" with verified income and protected demographic attributes are **scarce** on UCI, OpenML, and Kaggle due to strict student privacy laws (e.g., FERPA, GDPR, and Indonesia's UU PDP). Real Indonesian institutional aid records (such as *KIP-Kuliah*) are generally restricted to institutional repositories or aggregated statistics in papers rather than downloadable public CSVs, while ad-hoc Kaggle "scholarship" CSVs often lack verifiable provenance or licensing.

### 2.2 Comparative Evaluation of Candidate Datasets

| Dataset | Source & License | Size & Features | Sensitive Attributes | Eligibility / Target Label | Feasibility Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Predict Students' Dropout and Academic Success (UCI #697)** | UCI ML Repository; Realinho et al. (2022), *CC BY 4.0* | **4,424** rows, **36** attributes (demographics, parental occupation/education, grades, macro indicators) | `Gender` (~64.8% F / ~35.2% M), `Displaced`, `Marital status`, `International`, `Age at enrollment` | Real binary **`Scholarship holder`** (~24.8% Yes / ~75.2% No) & `Target` (Graduate ~49.9%, Dropout ~32.1%, Enrolled ~17.9%) | **Recommended Primary Dataset** (real academic records, CC BY 4.0, zero PII) |
| **Student Performance (UCI #320)** | UCI ML Repository; Cortez & Silva (2008) | 395 (Math) / 649 (Portuguese) rows, 33 attributes | `sex`, `address` (urban/rural), `Medu`/`Fedu`, `famsize` | **None** (only final grade `G3`; requires artificial grade cutoff) | **Not Recommended** (small sample, no scholarship label) |
| **OULAD (Open University Learning Analytics)** | Open University UK; Kuzilek et al. (2017) | ~32,593 students across 7 relational tables | `gender`, `disability`, `imd_band` (Index of Multiple Deprivation) | **None** (predicts course pass/fail/withdraw) | **Not Recommended** (multi-table ETL overhead, no scholarship label) |
| **LSAC National Longitudinal Bar Passage** | Wightman (1998) / secondary mirrors | ~20,000+ law students | `race`, `sex` | `pass_bar` / `zfygpa` | **Not Recommended** (law school bar exam domain, fragmented hosting) |
| **Ad-hoc Kaggle / KIP-Kuliah Datasets** | Various Kaggle uploads / closed campus data | Varies | Varies | Often synthetic/unverified on Kaggle; private in universities | **Not Recommended** as primary (unverified provenance or inaccessible) |
| **Controlled Synthetic Scholarship Dataset** | Custom seeded generator (Python) | Configurable (e.g., 2,000–5,000 rows) | `gender`, `region_type` (urban/rural), `disability_status` | Explicit simulated `eligible` label from `gpa`, `test_score`, `household_income`, `dependents`, + configurable bias | **Recommended Secondary / Fallback Mode** (with mandatory disclosure) |

*Note on UCI #697 figures:* The counts and approximate distributions cited above (~64.8% female, ~24.8% scholarship holders, ~49.9% graduate / ~32.1% dropout / ~17.9% enrolled) are **verified metadata from UCI documentation and published literature** (Realinho et al., 2022). Exact local descriptive statistics will be computed directly from the downloaded CSV in Phase 2—no experimental outputs are extrapolated here.

### 2.3 Candidate Target Framings for UCI #697 (Decision Point)
1. **Framing A — Direct `Scholarship holder` Prediction (Recommended):**
   - **Target:** `Scholarship holder` (`1` = recipient, `0` = non-recipient).
   - **Strict Leakage Prevention:** Must **exclude** post-enrollment variables (`Curricular units 1st/2nd sem`, `Tuition fees up to date`, `Debtor`, and `Target`) so the model only uses **pre-enrollment & socioeconomic attributes** (application mode/order, course, previous qualification & grade, admission grade, parental qualification/occupation, macroeconomic context, and demographic attributes).
   - **Disclosed Limitations:** Originating from Polytechnic Institute of Portalegre (Portugal), the dataset lacks a direct numeric household income column (parental occupation/qualification act as indirect socioeconomic proxies), and observed disparities in `Scholarship holder` may partially reflect legitimate means-testing criteria rather than unlawful discrimination.
2. **Framing B — Retention-Based Scholarship Screening (`Graduate` vs. `Dropout`):**
   - **Target:** Binary outcome `Graduate` (`1`) vs. `Dropout` (`0`), dropping `Enrolled` and removing `Scholarship holder` from predictors to simulate a merit/retention-based scholarship risk screener.

### 2.4 Synthetic Fallback & *Al-Shidq* Disclosure Rules
If a controlled synthetic scholarship simulator is included alongside UCI #697 (e.g., to demonstrate extreme bias scenarios or explicit household-income means-testing), the system and report **must**:
1. Display a prominent, non-dismissible UI banner (`"Synthetic / Simulated Data — For Pedagogical Scenario Testing Only"`).
2. Document the exact deterministic data-generation equations, random seed, and injected bias mechanism in the repository and IEEE report.
3. Never present synthetic simulation metrics as real-world empirical findings (per Section 7.1 *Al-Shidq*).

---

## 3. Technical Approach & Architecture Evaluation

### 3.1 Candidate Classification Models
Topic B requires auditing and debiasing a classification model. Keeping models lightweight ensures fast interactive UI updates, transparent explanations, and native `sample_weight` compatibility (required by both Reweighing and `ExponentiatedGradient`).

| Model | Interpretability | Training Speed | `sample_weight` Support | Complexity / Risk | Recommendation |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Logistic Regression** (`scikit-learn`) | **High** (direct feature coefficients / odds ratios) | Very fast (<0.5s) | Yes (native) | Low (requires standard scaling + one-hot encoding via `ColumnTransformer`) | **Primary Baseline Model** |
| **Random Forest** (`scikit-learn`) | **Moderate** (feature importances) | Fast (~1–2s) | Yes (native) | Low–Moderate (captures non-linear interactions like course × grade) | **Secondary Comparator** |
| **Decision Tree** (`scikit-learn`) | High (rule tree) | Very fast | Yes | Moderate (high variance without pruning) | Optional / redundant with RF |
| **HistGradientBoosting / LightGBM** | Low (needs SHAP) | Fast | Yes | Higher dependency / explainability overhead | **Avoid** (unnecessary complexity) |

### 3.2 Computational Fairness Metrics
Both mandatory metrics from Topic B are supported natively via `fairlearn.metrics.MetricFrame`:

1. **Demographic Parity (Statistical Parity):**
   - **Mathematical Definition:** Selection rate is equal across sensitive groups $a, b$:
     $$P(\hat{Y} = 1 \mid A = a) = P(\hat{Y} = 1 \mid A = b)$$
   - **Operational Metrics:**
     - `demographic_parity_difference`: $\max_a P(\hat{Y}=1 \mid A=a) - \min_a P(\hat{Y}=1 \mid A=a)$ (ideal = `0.0`).
     - `demographic_parity_ratio` (Disparate Impact Ratio): $\frac{\min_a P(\hat{Y}=1 \mid A=a)}{\max_a P(\hat{Y}=1 \mid A=a)}$ (ideal = `1.0`; commonly benchmarked against the U.S. EEOC four-fifths / 80% rule $\ge 0.80$).
2. **Equalized Odds:**
   - **Mathematical Definition:** Conditional on true eligibility $Y \in \{0, 1\}$, both True Positive Rate (TPR) and False Positive Rate (FPR) are equal across groups:
     $$P(\hat{Y} = 1 \mid Y = y, A = a) = P(\hat{Y} = 1 \mid Y = y, A = b), \quad \forall y \in \{0, 1\}$$
   - **Operational Metrics:**
     - `equalized_odds_difference`: $\max(\Delta\text{TPR}, \Delta\text{FPR})$ (ideal = `0.0`).
     - `equalized_odds_ratio`: $\min\left(\frac{\min \text{TPR}}{\max \text{TPR}}, \frac{\min \text{FPR}}{\max \text{FPR}}\right)$ (ideal = `1.0`).
3. **Known Fairness Trade-offs:** Because base rates $P(Y=1 \mid A=a)$ typically differ across demographic groups, a non-trivial classifier generally cannot satisfy Demographic Parity and Equalized Odds simultaneously, and enforcing either constraint typically introduces a measurable accuracy–fairness trade-off. Visualizing this Pareto trade-off is a key analytical contribution for the IEEE report.

### 3.3 Bias Mitigation Comparison (Pre-processing vs. In-processing)

| Method | Category | Mechanism & Formula / Reference | Pros | Limitations / Practical Notes | Recommendation |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Reweighing** | Pre-processing | Kamiran & Calders (2012): assigns training weight $W(a,y) = \frac{P(A=a)P(Y=y)}{P(A=a,Y=y)}$ to achieve statistical independence between $A$ and $Y$. | Preserves original student feature values (no distortion of grades); ~20 lines of pure NumPy; model-agnostic via `sample_weight`. | Primarily targets Demographic Parity (label–group independence); less direct control over FPR/TPR gaps. | **Primary Pre-processing Method** |
| **CorrelationRemover** | Pre-processing | Fairlearn (`fairlearn.preprocessing`): linearly projects out correlation between sensitive attributes and numeric features (tunable `alpha` $\in [0,1]$). | Native Fairlearn v0.15.0 support (`get_feature_names_out`); clean `ColumnTransformer` fit. | Modifies numerical feature representations, reducing raw clinical/academic interpretability. | **Optional Secondary Toggle** |
| **ExponentiatedGradient** | In-processing | Agarwal et al. (2018); Fairlearn (`fairlearn.reductions`): casts fair classification as a zero-sum game reduced to cost-sensitive learning. | Directly optimizes accuracy subject to `DemographicParity()` or `EqualizedOdds()` constraints (`eps` tolerance). | Returns a randomized mixture of classifiers (requires fixed random seed for reproducibility; slower than single fit). | **Primary In-processing Method** |
| **GridSearch** | In-processing | Fairlearn (`fairlearn.reductions`): searches deterministic predictors over Lagrange multipliers. | Deterministic output (easier for single-applicant lookup). | Less scalable if multiple sensitive intersections are used. | Optional deterministic comparator |

*(Post-processing methods such as Fairlearn `ThresholdOptimizer` require sensitive attributes at inference time and are kept out of primary scope since Topic B specifies pre-processing / in-processing.)*

### 3.4 Library & Python 3.13 Compatibility Evaluation
Verified against the local **Python 3.13.0** Windows environment:
- **`Fairlearn (>=0.15.0)` — Recommended:** Official Python 3.13 support verified starting from v0.15.0. Provides `MetricFrame`, `demographic_parity_difference/ratio`, `equalized_odds_difference/ratio`, `ExponentiatedGradient`, and `CorrelationRemover` with native `scikit-learn` compatibility.
- **`AIF360 (0.6.1)` — Not Recommended:** Despite metadata listing Python 3.10–3.13, `aif360` carries heavy optional dependencies (`tensorflow`, `torch`) and optimization backends (`cvxpy`, `ecos`, `scs`) that frequently trigger Windows C++ Build Tools errors and `numpy >= 2.0` / `scikit-learn` compatibility conflicts. Implementing Kamiran & Calders Reweighing directly in NumPy eliminates any need for AIF360.

### 3.5 Dashboard Framework Comparison

| Framework | Python 3.13 Support | Learning Curve & Dev Speed | Interactive Audit UX | Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **Streamlit** | **Yes** (officially supported) | **Lowest** — pure Python, rapid prototyping in hours | Strong: tabs, sidebar controls, Plotly charts, DataFrames, file download | **Recommended Framework** |
| **Gradio** | Yes | Low — optimized for single-input ML/LLM demos | Rigid for multi-chart comparative fairness tables & compliance dashboards | Not recommended |
| **Plotly Dash** | Yes | Medium–High — requires callback boilerplate | High customization, but overkill for an academic prototype | Not recommended |
| **FastAPI + Custom HTML/JS** | Yes | High — separate frontend/backend stack | Maximum control, highest risk of runtime UI bugs | Not recommended |

### 3.6 Proposed Lightweight Modular Architecture

```text
  [UCI #697 CSV / Synthetic Simulator]
                  │
                  ▼
     src/data_loader.py (Strict anti-leakage feature selection & splits)
                  │
        ┌─────────┴─────────┐
        ▼                   ▼
  src/models.py       src/mitigation.py
  (LogReg / RF)       (Reweighing + ExponentiatedGradient)
        │                   │
        └─────────┬─────────┘
                  ▼
     src/fairness_audit.py (Fairlearn MetricFrame: DP, EO, FPR/FNR, Acc)
                  │
                  ▼
     src/islamic_ethics.py (Sharia Compliance Gate + HITL Flagging + Citations)
                  │
                  ▼
       app.py (Streamlit Dashboard + Markdown/CSV Audit Export)
```

Proposed repository layout:
- `data/` — Cached/documented dataset & data card (`README.md`)
- `src/` — Pure Python modules (`data_loader.py`, `models.py`, `fairness_audit.py`, `mitigation.py`, `islamic_ethics.py`)
- `app.py` — Streamlit UI entry point
- `tests/` — `pytest` unit & pipeline sanity tests
- `research/` — Phase 1 feasibility report & documentation

---

## 4. Islamic Ethical Integration (Verifiable References & Code Mapping)

Per Section 2.3 and Section 6 (30% rubric weight), Islamic principles must be **explicitly engineered into the software** and backed by **valid, non-fabricated citations**.

### 4.1 Verified Primary Islamic Foundations

1. **Al-'Adl (Justice & Impartiality):**
   - **QS. An-Nahl (16:90):** *"Indeed, Allah orders justice and good conduct and giving [help] to relatives and forbids immorality and bad conduct and oppression..."*
   - **QS. An-Nisa (4:135):** *"O you who have believed, be persistently standing firm in justice, witnesses for Allah, even if it be against yourselves or parents and relatives. Whether one is rich or poor..."*
   - **QS. Al-Ma'idah (5:8):** *"...and do not let the hatred of a people prevent you from being just. Be just; that is nearer to righteousness..."*
2. **Al-Musawah (Human Equality & Non-Discrimination):**
   - **QS. Al-Hujurat (49:13):** *"O humanity! Indeed, We created you from a male and a female, and made you into peoples and tribes so that you may know one another. Surely the most noble of you in the sight of Allah is the most righteous among you..."*
   - **Hadith of the Farewell Sermon (*Musnad Ahmad*, no. 23489):** *"There is no superiority of an Arab over a non-Arab, nor of a non-Arab over an Arab, nor of a white person over a black person, nor of a black person over a white person, except by taqwa."* (Graded **Sahih** by Shaykh Shu'ayb al-Arna'ut in his *tahqiq* of *Musnad Ahmad*; corroborated across *Sahih* collections.)
3. **Hifz al-Mal (Preservation & Just Circulation of Wealth):**
   - **QS. Al-Hashr (59:7):** *"...so that it [wealth] will not be a perpetual distribution among the rich from among you..."*
   - **Classical *Maqashid al-Shariah* Framework:** *Hifz al-Mal* is one of the five universal essentials (*Al-Daruriyyat al-Khams*), initially formalized by **Imam Al-Ghazali** (*Al-Mustasfa min 'Ilm al-Usul*) and systematically developed by **Imam Al-Shatibi** (*Al-Muwafaqat fi Usul al-Shariah*). In scholarship allocation, unjust exclusion of needy students harms educational and economic mobility, whereas misallocation wastes public/trust funds.
4. **Prevention of Harm (*La Dharar wa la Dhirar* & *Dar' al-Mafasid*):**
   - **Hadith *"La darar wa la dirar"* ("There should be neither harming nor reciprocating harm"):** Recorded in **Imam An-Nawawi's *Al-Arba'in an-Nawawiyyah*, Hadith 32** (graded **Hasan** by Imam An-Nawawi due to multiple corroborating routes) and **Sunan Ibn Majah, nos. 2340 & 2341**. *(Scholarly transparency note: isolated print chains in Sunan Ibn Majah 2340/2341 are graded Da'if in Darussalam editions due to individual chain flaws, but master hadith scholars—including An-Nawawi, Al-Albani, and Shu'ayb al-Arna'ut—authenticate the hadith overall as **Hasan / Sahih Lighairihi** via corroborating companion pathways.)*
   - **Qawaid Fiqhiyyah (Legal Maxims):** ***Al-dararu yuzal*** ("Harm must be eliminated," codified in *Majallat al-Ahkam al-'Adliyyah*, **Article 20**) and ***Dar' al-mafasid muqaddam 'ala jalb al-masalih*** ("Warding off harm takes precedence over securing benefit").
5. **Supporting Governance — *Amanah* & *Al-Shidq*:**
   - **QS. An-Nisa (4:58):** *"Indeed, Allah commands you to return trusts [amanah] to their rightful owners; and when you judge between people, judge with fairness..."*
   - Directly supports transparent model governance, reproducible audit trails, and honest disclosure of data limitations (*Al-Shidq*).

### 4.2 Traceability Matrix: Islamic Principles → Software Implementation

| Islamic Principle | Verified Reference(s) | Software Module & Functional Behavior |
| :--- | :--- | :--- |
| **Al-'Adl** (Justice) | QS. 16:90; QS. 4:135; QS. 5:8 | `src/fairness_audit.py` computes **Equalized Odds** (equal TPR/FPR for equally qualified applicants); `src/models.py` exposes Logistic Regression coefficients so decisions are inspectable rather than opaque. |
| **Al-Musawah** (Equality) | QS. 49:13; *Musnad Ahmad* 23489 (*Sahih*) | `src/data_loader.py` strips protected attributes from scoring inputs ("fairness through unawareness" baseline check) while retaining them for **Demographic Parity** and **proxy-correlation** auditing. |
| **Hifz al-Mal** (Just Wealth Circulation) | QS. 59:7; Al-Ghazali (*Al-Mustasfa*); Al-Shatibi (*Al-Muwafaqat*) | `src/fairness_audit.py` & `app.py` break down **False Negative Rate** (wrongly denied needy/qualified applicants) vs. **False Positive Rate** (misallocated funds) across socioeconomic and demographic subgroups before and after mitigation. |
| **La Dharar wa la Dhirar / Dar' al-Mafasid** (Harm Prevention) | Nawawi 40:32 (*Hasan*); Ibn Majah 2340–2341; *Majallat* Art. 20 (*Al-dararu yuzal*); *Dar' al-mafasid* | `src/islamic_ethics.py` implements an explicit **Sharia Ethical Compliance Gate** (e.g., flagging models failing Disparate Impact $\ge 0.80$ or Equalized Odds $\le 0.10$ as non-compliant), generates a **Human-in-the-Loop (HITL) Review Queue** for borderline/disadvantaged rejections (`0.35 <= p <= 0.50`), and frames the accuracy–fairness curve as prioritizing harm elimination over raw accuracy. |
| **Amanah & Al-Shidq** (Trust & Honesty) | QS. 4:58; Assignment Section 7.1 | Fixed random seeds, transparent data provenance panel, mandatory synthetic-data warning banner, and downloadable Markdown/CSV audit logs. |

---

## 5. Scope, MVP Feature Set, Risks & Unresolved Questions

### 5.1 Minimal Complete MVP Feature Set (6 Core Features)
1. **Dataset Loader & Provenance Panel:** Load UCI #697 (default, leakage-free pre-enrollment feature set) with an optional, clearly badged Controlled Synthetic Simulator.
2. **Baseline Model & Fairness Audit:** Train Logistic Regression and Random Forest; display accuracy, F1, confusion matrices, and Fairlearn `MetricFrame` breakdowns for Demographic Parity and Equalized Odds.
3. **Pre-processing & In-processing Mitigation Benchmark:** Compare Baseline vs. Reweighing (pre-processing) vs. `ExponentiatedGradient` (in-processing) side-by-side with an accuracy–fairness trade-off chart.
4. **Sharia Ethical Audit Tab (`src/islamic_ethics.py`):** Automated compliance pass/fail badges, configurable fairness thresholds, HITL borderline rejection queue, and grounded Islamic ethical explanations with citations.
5. **Individual What-If / Counterfactual Tester:** Adjust an applicant profile and flip sensitive attributes (e.g., `Gender`, `Displaced`) to verify whether individual predictions change unfairly.
6. **Audit Report Export & Verification Tests:** One-click Markdown/CSV export for inclusion in the IEEE report + `pytest` suite verifying no data leakage, deterministic seeds, and valid metric calculations.

### 5.2 Explicitly Out of Scope (Anti-Bloat Guardrails)
- User authentication / RBAC / login portals or external production databases (PostgreSQL/Redis).
- Cloud hosting, Docker, Kubernetes, or microservices architectures.
- Deep learning / PyTorch / TensorFlow or `AIF360`.
- LLM/RAG chatbots (belongs to Topic A, not Topic B).
- Scraping private university or government scholarship portals.

### 5.3 Risk & Blocker Matrix

| Risk / Blocker | Category | Severity | Mitigation Strategy |
| :--- | :--- | :---: | :--- |
| **Target / Feature Leakage in UCI #697** (using 1st/2nd-semester grades or `Debtor` to predict `Scholarship holder`) | Technical / Academic | **High** | Enforce strict pre-enrollment column allowlist in `src/data_loader.py` and verify via `pytest` unit test. |
| **Observational Disparity vs. Unlawful Bias** (UCI #697 lacks numeric household income; means-testing may explain disparity) | Academic | **Medium** | Frame UCI #697 explicitly as an observational institutional audit in the IEEE report; optionally supplement with the controlled synthetic simulator for causal clarity. |
| **Small Subgroup Variance** (e.g., `International` students may be too sparse for stable EO rates) | Technical | **Medium** | Default audits to well-populated attributes (`Gender`, `Displaced`, `Age Group`) and warn when subgroup count $n < 30$. |
| **`ExponentiatedGradient` Randomization Variance** | Technical | **Low–Med** | Fix `random_state` globally for reproducibility and document the randomized classifier behavior (optionally compare with deterministic `GridSearch`). |
| **Demographic Parity vs. Equalized Odds Conflict** | Analytical | **Medium** | Explain impossibility/trade-off mathematically in the UI and IEEE report; allow selecting the constraint mode in `ExponentiatedGradient`. |
| **Teammate Environment Drift (Windows / Python 3.13)** | Engineering | **Medium** | Pin tested compatible versions in `requirements.txt` (`fairlearn>=0.15.0`, `scikit-learn`, `streamlit`, `plotly`, `pytest`) and avoid `aif360`. |
| **Academic Integrity / IEEE Format Compliance** | Academic | **High** | Zero fabricated results or citations; include AI Transparency Declaration; budget time for the 8–12 pp. IEEE report and 7–10 min 1080p video. |

### 5.4 Epistemic Transparency Summary

| Classification | Statements |
| :--- | :--- |
| **Verified Findings** | • `Panduan_Tugas_Besar_ICT_dan_Islam.docx` exists at workspace root; `references/` is empty.<br>• Topic B requires Demographic Parity, Equalized Odds, pre/in-processing debiasing, code-level Sharia integration, 8–12 pp. IEEE report, and 7–10 min 1080p demo.<br>• Local Python is `3.13.0` on Windows.<br>• UCI #697 has 4,424 rows, 36 attributes, CC BY 4.0, binary `Scholarship holder` and `Gender`.<br>• Fairlearn `>=0.15.0` and Streamlit support Python 3.13; AIF360 carries Windows/Python 3.13 build risks.<br>• All cited Qur'an verses, Hadith gradings (*Musnad Ahmad* 23489 *Sahih*; Nawawi 32 *Hasan*; Ibn Majah 2340–2341 chain nuance), and *Majallat* Art. 20 are verified. |
| **Working Assumptions** | • Teammates have internet access to install PyPI packages (`pip`) and download UCI #697 in Phase 2.<br>• Group consists of 3–4 members covering the 4 roles defined in Section 2.1.<br>• Exact subgroup counts and baseline fairness disparities on UCI #697 will only be known after empirical execution in Phase 2. |
| **Recommendations** | • Adopt **UCI #697 (Framing A: pre-enrollment `Scholarship holder`)** + optional labeled synthetic simulator.<br>• Use **Python 3.13 + `scikit-learn` + `Fairlearn >=0.15.0` + `Streamlit`** (no `AIF360`).<br>• Use **Logistic Regression + Random Forest**, **Reweighing** (pre-processing) + **`ExponentiatedGradient`** (in-processing), and **`src/islamic_ethics.py`** compliance gate. |

### 5.5 Unresolved Questions for Project Owner Approval
Before proceeding to Phase 2 (environment setup and implementation), please confirm:
1. **UCI #697 Target Framing:** Approve **Framing A** (predicting `Scholarship holder` strictly from pre-enrollment features) or **Framing B** (`Graduate` vs. `Dropout` retention screening), and confirm whether to include the **secondary Synthetic Simulator**.
2. **Default Sensitive Attributes:** Approve auditing `Gender`, `Displaced`, and `Age Group` (`<=20` vs `>20`) as the default protected/sensitive attributes.
3. **Dashboard UI Language:** Should the Streamlit interface be in **Indonesian** (matching the course guide), **English**, or **Bilingual**?
4. **Project Logistics:** Confirm the 3–4 team member role assignments, target GitHub/GitLab repository host, and exact calendar dates for Milestones 1 (Week 9), 2 (Week 12), and 3 (Week 15).
5. **Workspace Housekeeping:** Confirm whether `Panduan_Tugas_Besar_ICT_dan_Islam.docx` should remain at the root or be moved into `references/`.

---

## 6. Authoritative References & Source Links

- **Assignment Guide (Local):** [`references/Panduan_Tugas_Besar_ICT_dan_Islam.docx`](../references/Panduan_Tugas_Besar_ICT_dan_Islam.docx)
- **Datasets:**
  - Realinho, V., Machado, J., Baptista, L., & Martins, M. V. (2022). *Predict Students' Dropout and Academic Success* (UCI ML Repository #697). https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success
  - Cortez, P., & Silva, A. M. G. (2008). *Student Performance* (UCI ML Repository #320). https://archive.ics.uci.edu/dataset/320/student+performance
  - Kuzilek, J., Hlosta, M., & Zdrahal, Z. (2017). *Open University Learning Analytics Dataset (OULAD)*. https://analyse.kmi.open.ac.uk/open_dataset
  - Wightman, L. F. (1998). *LSAC National Longitudinal Bar Passage Study*. Law School Admission Council.
- **Fairness Algorithms & Tooling:**
  - Kamiran, F., & Calders, T. (2012). *Data preprocessing techniques for classification without discrimination*. Knowledge and Information Systems, 33(1), 1–33.
  - Agarwal, A., Beygelzimer, A., Dudík, M., Langford, J., & Wallach, H. (2018). *A Reductions Approach to Fair Classification*. ICML 2018 (PMLR 80:60–69). https://proceedings.mlr.press/v80/agarwal18a.html
  - Fairlearn Documentation & PyPI: https://fairlearn.org/ | https://pypi.org/project/fairlearn/
  - Scikit-learn Documentation: https://scikit-learn.org/
  - Streamlit Documentation & PyPI: https://streamlit.io/ | https://pypi.org/project/streamlit/
  - AIF360 PyPI (evaluated and excluded): https://pypi.org/project/aif360/
- **Islamic Primary & Classical Jurisprudence References:**
  - Qur'an (Sahih International): QS. An-Nahl (16:90) https://quran.com/16/90 | QS. An-Nisa (4:135) https://quran.com/4/135 | QS. Al-Ma'idah (5:8) https://quran.com/5/8 | QS. Al-Hujurat (49:13) https://quran.com/49/13 | QS. Al-Hashr (59:7) https://quran.com/59/7 | QS. An-Nisa (4:58) https://quran.com/4/58
  - Hadith: *Al-Arba'in an-Nawawiyyah* Hadith 32 https://sunnah.com/nawawi40:32 | *Sunan Ibn Majah* 2340 https://sunnah.com/ibnmajah:2340 | *Sunan Ibn Majah* 2341 https://sunnah.com/ibnmajah:2341 | *Musnad Ahmad* no. 23489 (*tahqiq* Shu'ayb al-Arna'ut, graded *Sahih*)
  - Classical *Maqashid* & *Qawaid Fiqhiyyah*: Al-Ghazali, *Al-Mustasfa min 'Ilm al-Usul*; Al-Shatibi, *Al-Muwafaqat fi Usul al-Shariah*; *Majallat al-Ahkam al-'Adliyyah* (Article 20: *Al-dararu yuzal*).
