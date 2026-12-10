# Project Plan — AdilAI (Final Approved Phase 3 Scope)

**Project Working Name:** **AdilAI**  
**Course:** ICT dan Islam — Program Studi Teknik Informatika (TA 2026/2027)  
**Topic:** Topic B — *Sistem Audit dan Mitigasi Bias Algoritma pada Layanan Akademik*  
**Platform & UI Language:** Local **Streamlit** Web Dashboard (**Bahasa Indonesia**)  
**Reference Guide:** [`references/Panduan_Tugas_Besar_ICT_dan_Islam.docx`](../references/Panduan_Tugas_Besar_ICT_dan_Islam.docx)  
**Development Status:** **Frozen** (Phase 4 final corrections complete; future code changes limited to genuine bugs, academic accuracy corrections, or mandatory assignment requirements).

---

## 1. Final Approved Scope & Guardrails

### 1.1 In-Scope (Implemented in Phase 3)
- **Dataset:** UCI #697 (*Predict Students' Dropout and Academic Success*, `4.424` rows, `37` columns, `CC BY 4.0`) at [`data/raw/uci_697.csv`](../data/raw/uci_697.csv).
- **Framing & Review Corrections:** Audit a **Logistic Regression** classifier trained to reproduce **historical scholarship status** (`Scholarship holder`) from `14` pre-enrollment predictors (`Gender` excluded from inputs). Framed strictly as an **educational decision-support and auditing prototype**:
  - Historical scholarship status is **not** objectively verified eligibility.
  - Missing household income and proxy mechanisms (`Course`, parental background) are plausible hypotheses that have **not** been empirically established causally.
  - Exact timing of pre-enrollment features relative to scholarship allocation is not fully established in UCI #697.
  - Subgroup sizes support **descriptive** fairness analysis, not inferential statistical stability.
  - Lower DPD and EOD do **not** necessarily imply substantively fairer outcomes (explicitly addressing the observed **leveling-down** effect: decreased Female TPR with unchanged Male TPR).
  - Fairness metrics do **not** prove historical discrimination or constitute Sharia compliance certification.
- **Model & Mitigation:** **Logistic Regression** only (`scikit-learn`), fixed stratified `80/20` train/test split (`random_state=42`), mitigated via **Kamiran & Calders (2012) Reweighing** computed strictly on training data.
- **Sensitive Attributes:** **`Gender`** (`Perempuan (0)` vs. `Laki-laki (1)`) as primary attribute; **`Displaced`** and **`Age Group`** (`<=20` vs `>20`) as secondary read-only audits (explicitly noting Reweighing was optimized for `Gender`).
- **Islamic Ethical Integration:** Lightweight metric-driven observations and warnings in [`src/ethics.py`](../src/ethics.py) using heuristic demonstration thresholds (never a numerical Sharia score or certification) and verified primary citations (`QS. 16:90, 4:135, 5:8, 49:13, 59:7, 4:58`, `HR. Muslim no. 2564c`, `Hadis ke-32 Al-Arba'in an-Nawawiyyah`, `Majallat Pasal 20`, `Al-Mustasfa`, `Al-Muwafaqat`).

### 1.2 Explicitly Out of Scope (Superseded from Phase 1)
- Random Forest, `ExponentiatedGradient` (deferred), synthetic simulator UI, individual scholarship eligibility prediction, authentication/RBAC, databases, external APIs, or cloud/Docker deployment.

---

## 2. Implemented Modular Architecture

```text
.
├── data/raw/uci_697.csv             # Cached authoritative UCI #697 CSV
├── experiments/
│   ├── poc_validation.py            # Phase 2 PoC script (preserved as experimental evidence)
│   └── poc_results.json             # Phase 2 PoC JSON output (preserved)
├── src/
│   ├── __init__.py
│   ├── data_loader.py               # Load UCI #697, schema validation, 14-feature allowlist, 80/20 split
│   ├── modeling.py                  # ColumnTransformer + LogisticRegression train/predict & coefficients
│   ├── mitigation.py                # Kamiran & Calders (2012) Reweighing (training split only)
│   ├── fairness.py                  # MetricFrame-compatible audit, DPD, EOD, None for undefined metrics, leveling-down
│   └── ethics.py                    # Metric-driven Islamic ethical observations, heuristic warnings, verified citations
├── tests/
│   └── test_adilai.py               # Pytest suite (schema, split, Reweighing, fixtures, PoC reproduction, AppTest)
├── app.py                           # Indonesian 5-tab Streamlit dashboard
├── pyproject.toml                   # Pytest configuration
├── requirements.txt                 # Pinned verified Python 3.13 dependencies
├── .gitignore                       # Excludes .venv, caches, secrets, review/
└── README.md                        # Portable setup instructions, limitations, 3-member roles & AI declaration draft
```

---

## 3. Indonesian Dashboard Design (5-Tab Structure)

| Tab UI | Fungsi Utama | Komponen Utama |
| :--- | :--- | :--- |
| **1. Ringkasan** | Konteks AdilAI, peringatan edukatif & status historis, ringkasan KPI. | 4 kartu metrik (`Accuracy`, `Balanced Accuracy`, `DPD`, `EOD`) + ringkasan temuan & catatan *leveling down*. |
| **2. Eksplorasi Dataset** | Provenans UCI #697 (`CC BY 4.0`), distribusi subkelompok, seleksi fitur. | Grafik & tabel deskriptif (`Gender`, `Displaced`, `Age Group`), tabel kolom terkecuali & catatan ketidakpastian *timing* fitur. |
| **3. Evaluasi Model** | Evaluasi Baseline Logistic Regression pada data uji (`n=885`). | Metrik kinerja, *Confusion Matrix* heatmap, peringatan *recall* rendah, & grafik 12 koefisien teratas (non-kausal). |
| **4. Audit dan Mitigasi Bias** | Perbandingan Baseline vs. Reweighing secara berdampingan. | Pemilih atribut (`Gender` utama; `Displaced`/`Age Group` sekunder dengan banner optimasi Gender), grafik *trade-off* kinerja vs. disparitas, tabel subkelompok (menampilkan `Tidak terdefinisi` jika ada metrik tak terdefinisi), penjelasan *leveling down*, & tabel bobot latih $W(a,y)$. |
| **5. Etika Islam dan Batasan Metodologis** | Refleksi etika berbasis metrik aktual & rujukan terverifikasi. | Peringatan dinamis berbasis ambang heuristik (bukan sertifikasi syariah), tabel rujukan primer, 5 batasan metodologis utama, & unduhan ringkasan Markdown. |

---

## 4. Requirement & Rubric Traceability Matrix

| Persyaratan Resmi (`Panduan_Tugas_Besar_ICT_dan_Islam.docx`) | Implementasi di AdilAI |
| :--- | :--- |
| **Fungsionalitas & Kualitas Teknis (35%)** | Arsitektur modular `src/`, penanganan error skema/subkelompok kosong, `requirements.txt` terverifikasi di Python 3.13, 12 tes `pytest`, dasbor Streamlit 5 tab. |
| **Topik B — Audit & Mitigasi Klasifikasi** | Logistic Regression pada layanan akademik (`UCI #697`), metrik wajib **DPD** & **EOD**, mitigasi pre-processing **Reweighing**. |
| **Integrasi Etika & Syariah (30%)** | `src/ethics.py` + Tab 5 UI menghasilkan observasi & peringatan dinamis berbasis metrik aktual (*Al-'Adl*, *Al-Musawah*, *Hifz al-Mal*, *La Dharar wa la Dhirar*, *Amanah/Al-Shidq*) tanpa sertifikasi numerik palsu. |
| **Dokumentasi & Laporan Ilmiah (20%)** | `README.md` portabel, dokumen validasi di `research/`, dan kesiapan untuk penyusunan laporan ilmiah IEEE (8–12 hlm) pada fase berikutnya. |
| **Presentasi & Respon Akademik (15%)** | Siap didemonstrasikan pada fase akhir (video 7–10 menit, 1080p) dengan transparansi penuh atas *trade-off* dan batasan empiris. |
| **Tata Tertib & Integritas Akademik (Bab 7)** | *Al-Shidq* (metrik dihitung langsung dari prediksi model, rujukan terverifikasi) + draf deklarasi transparansi AI di `README.md`. |

---

## 5. Proposed Team Roles (3 Human Members) & Milestones

Menggabungkan empat peran resmi pada [`references/Panduan_Tugas_Besar_ICT_dan_Islam.docx`](../references/Panduan_Tugas_Besar_ICT_dan_Islam.docx) (Bab 2.1) menjadi **3 usulan pembagian tanggung jawab anggota** (tanpa mengklaim kontribusi yang belum dilakukan):

| Anggota | Rencana Pembagian Tanggung Jawab | Identitas |
| :--- | :--- | :---: |
| **Anggota 1** | Koordinasi proyek, pengembangan aplikasi (`src/`, `app.py`), *machine learning* (Logistic Regression & Reweighing), pengujian teknis (`pytest`), serta penyediaan materi teknis bagi penyusunan laporan IEEE. | **TBD** |
| **Anggota 2** | Riset etika Islam, verifikasi rujukan keagamaan, penyusunan proposal proyek, serta penyusunan laporan ilmiah IEEE secara kolaboratif bersama Anggota 3 (berbasis materi teknis dari Anggota 1). | **TBD** |
| **Anggota 3** | Dokumentasi aplikasi (`README.md`), pengujian dari sisi pengguna (*user-facing testing*), penyuntingan video demonstrasi, serta penyusunan laporan ilmiah IEEE secara kolaboratif bersama Anggota 2 (berbasis materi teknis dari Anggota 1). | **TBD** |
| **Seluruh Anggota** | Penjelasan dalam video demonstrasi dan presentasi akhir (*Gelar Karya*). | **TBD** |

### Milestones (Bab 4)
| Milestone | Target Week | Calendar Date | Required Deliverables |
| :--- | :---: | :---: | :--- |
| **Milestone 1 — Proposal Proyek** | Week 9 | **TBD** | Proposal (latar belakang, arsitektur AdilAI, validasi UCI #697, landasan syariah). |
| **Milestone 2 — Progress Review & Technical Demo** | Week 12 | **TBD** | Purwarupa lokal Streamlit (5 tab), pipeline audit + Reweighing terverifikasi, evaluasi etika Islam. |
| **Milestone 3 — Final Submission & Gelar Karya** | Week 15 | **TBD** | Repositori final + `README.md`, Laporan Ilmiah IEEE (8–12 hlm), Video Demo (7–10 mnt, 1080p), Deklarasi Transparansi AI, & Sidang Demo. |
