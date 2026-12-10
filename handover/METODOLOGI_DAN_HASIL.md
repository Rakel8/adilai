# Metodologi dan Hasil Eksperimen Aktual AdilAI

Dokumen ini menyajikan konfigurasi eksperimen, rincian fitur, serta **seluruh angka hasil aktual** yang direproduksi dari kode AdilAI dan bukti eksperimen Fase 2 (`experiments/poc_results.json`). **Tidak ada angka yang dimodifikasi, dituning terhadap data uji, atau ditambah-tambahkan.**

---

## 1. Konfigurasi Lingkungan & Eksperimen

- **Lingkungan Terverifikasi:** Windows, Python `3.13.0`, `numpy==2.5.5`, `pandas==3.1.2`, `scikit-learn==1.10.0`, `fairlearn==0.15.0`, `streamlit==1.68.0`, `plotly==7.2.0`, `pytest==9.2.0`.
- **Sumber Data:** UCI Machine Learning Repository ID `697` (*Predict Students' Dropout and Academic Success*, Realinho et al., 2022, lisensi `CC BY 4.0`).
- **Pembagian Data (*Split*):** Stratified `80%` latih / `20%` uji dengan `random_state = 42`:
  - Total: `4.424` baris (`24,84%` positif `Scholarship holder`)
  - Data latih: `3.539` baris (`24,84%` / `0,248375` positif)
  - Data uji (*untouched*): `885` baris (`24,86%` / `0,248588` positif; `569` Perempuan, `316` Laki-laki)
- **Pipeline Preprocessing (hanya *fit* pada `X_train`):**
  - `StandardScaler()` untuk `4` fitur numerik + `OneHotEncoder(handle_unknown="ignore", sparse_output=False)` untuk `10` fitur kategorikal (`14` fitur mentah $\rightarrow$ `195` kolom terkode).
- **Model:**
  - **Baseline:** `LogisticRegression(max_iter=1000, random_state=42)` tanpa bobot sampel dan tanpa atribut `Gender` dalam `X`.
  - **Mitigasi (Reweighing):** `LogisticRegression(max_iter=1000, random_state=42)` yang sama, dilatih dengan `sample_weight` dari rumus Kamiran & Calders (2012) pada `(y_train, s_gender_train)`.

---

## 2. Seleksi Fitur & Pencegahan Kebocoran Data

| Kelompok | Jumlah Kolom | Daftar Kolom / Penjelasan |
| :--- | :---: | :--- |
| **Target (`y`)** | `1` | `Scholarship holder` (`1` = penerima historis, `0` = non-penerima historis) |
| **Atribut Sensitif Utama (`A`)** | `1` | `Gender` (`0` = Perempuan, `1` = Laki-laki) — dikeluarkan dari `X` model utama, disimpan untuk audit & Reweighing |
| **Fitur Numerik (`X_num`)** | `4` | `Application order`, `Previous qualification (grade)`, `Admission grade`, `Age at enrollment` |
| **Fitur Kategorikal (`X_cat`)** | `10` | `Application mode`, `Course`, `Daytime/evening attendance`, `Previous qualification`, `Mother's qualification`, `Father's qualification`, `Mother's occupation`, `Father's occupation`, `Educational special needs`, `Displaced` |
| **Dikecualikan — Kebocoran Akademik** | `13` | `Target` dan 12 kolom `Curricular units 1st/2nd sem (...)` |
| **Dikecualikan — Status Keuangan Pasca-Daftar** | `2` | `Debtor`, `Tuition fees up to date` (berpotensi tercampur dengan kepemilikan beasiswa) |
| **Dikecualikan — Makro & Demografi Lain** | `6` | `Unemployment rate`, `Inflation rate`, `GDP`, `Nacionality`, `International`, `Marital Status` |

> **Catatan *Timing* Fitur:** Fitur pasca-semester yang jelas bocor telah dikeluarkan, namun urutan waktu pencatatan yang tepat antara seluruh fitur pendaftaran dan keputusan pemberian beasiswa pada data asli tidak sepenuhnya terdokumentasi di UCI #697.

---

## 3. Tabel Siap Adaptasi untuk Laporan IEEE

### Tabel 1 — Distribusi Dataset UCI #697 per Subkelompok (`n = 4.424`)

| Atribut | Subkelompok | Jumlah (`n`) | Penerima Historis (`Y=1`) | Non-Penerima (`Y=0`) | Laju Penerima Historis |
| :--- | :--- | ---: | ---: | ---: | ---: |
| **Keseluruhan** | Semua Mahasiswa | `4.424` | `1.099` | `3.325` | `24,84%` |
| **Gender (Utama)** | `Perempuan (0)` | `2.868` | `867` | `2.001` | `30,23%` |
| **Gender (Utama)** | `Laki-laki (1)` | `1.556` | `232` | `1.324` | `14,91%` |
| **Displaced (Sekunder)** | `Tidak Merantau (0)` | `1.998` | `427` | `1.571` | `21,37%` |
| **Displaced (Sekunder)** | `Merantau / Displaced (1)` | `2.426` | `672` | `1.754` | `27,70%` |
| **Age Group (Sekunder)** | `<=20 tahun` | `2.551` | `829` | `1.722` | `32,50%` |
| **Age Group (Sekunder)** | `>20 tahun` | `1.873` | `270` | `1.603` | `14,42%` |

*(Atribut seperti `International` [`110` mahasiswa] dan `Marital Status` [kategori 3/5/6 hanya `4`–`25` mahasiswa] tidak diaudit karena terlalu jarang/timpang.)*

### Tabel 2 — Bobot Pelatihan Reweighing Kamiran & Calders (`n_train = 3.539`)

| Sel `(Gender, Scholarship holder)` | Bobot $W(a, y)$ | Makna |
| :--- | :---: | :--- |
| `A=0 (Perempuan), Y=0` | `1,0733` (`1.073283`) | Sedikit dinaikkan bobotnya |
| `A=0 (Perempuan), Y=1` | `0,8288` (`0.828759`) | Diturunkan bobotnya (kelompok penerima historis mayoritas) |
| `A=1 (Laki-laki), Y=0` | `0,8876` (`0.887633`) | Diturunkan bobotnya |
| `A=1 (Laki-laki), Y=1` | `1,6210` (`1.620975`) | Dinaikkan kuat bobotnya (kelompok penerima historis paling jarang) |

### Tabel 3 — Perbandingan Kinerja & Keadilan Keseluruhan (`Gender` di Luar Fitur Input, `n_test = 885`)

| Metrik | Baseline LogReg | Reweighed LogReg | Selisih (Reweighed - Baseline) |
| :--- | :---: | :---: | :---: |
| **Accuracy** | `0,7582` | `0,7503` | `-0,0079` |
| **Balanced Accuracy** | `0,5866` | `0,5631` | `-0,0235` |
| **Precision** | `0,5294` | `0,4941` | `-0,0353` |
| **Recall** | `0,2455` | `0,1909` | `-0,0545` |
| **F1 Score** | `0,3354` | `0,2754` | `-0,0600` |
| **Selection Rate** | `0,1153` | `0,0960` | `-0,0192` |
| **Demographic Parity Difference (DPD)** | `0,1202` | `0,0805` | **`-0,0397` (-33,0%)** |
| **Equalized Odds Difference (EOD)** | `0,1857` | `0,1182` | **`-0,0674` (-36,3%)** |

### Tabel 4 — Confusion Matrix pada Data Uji (`n_test = 885`, Aktual `220` Positif & `665` Negatif)

| Model | True Negative (TN) | False Positive (FP) | False Negative (FN) | True Positive (TP) |
| :--- | :---: | :---: | :---: | :---: |
| **Baseline LogReg** | `617` | `48` | `166` | `54` |
| **Reweighed LogReg** | `622` | `43` | `178` | `42` |

### Tabel 5 — Rincian Kinerja Subkelompok `Gender` (Data Uji, `n_test = 885`)

| Model | Subkelompok (`n`) | Selection Rate | TPR (Recall) | FPR | FNR | Accuracy |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Baseline** | `Perempuan (0)` (`n=569`) | `0,1582` | `0,2809` | `0,1023` | `0,7191` | `0,7047` |
| **Baseline** | `Laki-laki (1)` (`n=316`) | `0,0380` | `0,0952` | `0,0292` | `0,9048` | `0,8544` |
| **Reweighed** | `Perempuan (0)` (`n=569`) | `0,1248` | `0,2135` | `0,0844` | `0,7865` | `0,6960` |
| **Reweighed** | `Laki-laki (1)` (`n=316`) | `0,0443` | `0,0952` | `0,0365` | `0,9048` | `0,8481` |

### Tabel 6 — Audit Sekunder *Read-Only* pada Prediksi Model Utama (`n_test = 885`)

*(Catatan: Pembobotan Reweighing dioptimalkan untuk `Gender`, bukan untuk `Displaced` atau `Age Group`.)*

| Atribut Sekunder | Model | DPD | EOD | Selection Rate per Subkelompok |
| :--- | :--- | :---: | :---: | :--- |
| **Displaced** | Baseline | `0,0456` | `0,0518` | `Displaced (1)`: `0,1358` vs. `Not Displaced (0)`: `0,0902` |
| **Displaced** | Reweighed (pada Gender) | `0,0152` | `0,0339` | `Displaced (1)`: `0,1029` vs. `Not Displaced (0)`: `0,0877` |
| **Age Group** | Baseline | `0,1576` | `0,2340` | `<=20`: `0,1797` vs. `>20`: `0,0221` |
| **Age Group** | Reweighed (pada Gender) | `0,1345` | `0,1642` | `<=20`: `0,1511` vs. `>20`: `0,0166` |

### Tabel 7 — Uji Diagnostik Pembanding (`Gender` Dimasukkan Langsung ke Input `X`)

*(Dilakukan sekali dalam PoC Fase 2 untuk menguji efek penghapusan `Gender`.)*

| Varian Pipeline | Accuracy | Balanced Accuracy | Recall | DPD (`Gender`) | EOD (`Gender`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Baseline (`Gender` di dalam `X`)** | `0,7616` | `0,6026` | `0,2864` | `0,1909` | `0,3245` |
| **Reweighed (`Gender` di dalam `X`)** | `0,7480` | `0,5571` | `0,1773` | `0,0341` | `0,0457` |

---

## 4. Interpretasi Jujur: Trade-Off, Leveling Down & Penundaan `ExponentiatedGradient`

1. **Daya Prediksi Lemah & False Negative Sangat Tinggi:**
   Akurasi Baseline (`0,7582`) hampir sama dengan tebakan kelas mayoritas (`0,7514`), dengan *Balanced Accuracy* `0,5866` dan *Recall* hanya `0,2455` (`166` dari `220` penerima historis gagal terdeteksi). Ketiadaan fitur pendapatan rumah tangga mungkin berkontribusi terhadap rendahnya daya prediksi ini, meskipun hubungan kausal tersebut **belum dibuktikan secara empiris**.
2. **Disparitas Tetap Ada Tanpa `Gender` di Fitur Input:**
   Walaupun `Gender` sudah dihapus dari 14 fitur input, Baseline tetap menunjukkan `DPD = 0,1202` dan `EOD = 0,1857`. Hubungan proksi tidak langsung melalui fitur seperti program studi (`Course`) atau latar belakang orang tua masuk akal secara konseptual, namun mekanisme kausal spesifiknya **belum dibuktikan secara empiris**.
3. **Pertukaran Kinerja vs. Keadilan & Efek *Leveling Down*:**
   Reweighing berhasil menurunkan `DPD` (`-33,0%`) dan `EOD` (`-36,3%`). Akan tetapi:
   - *Accuracy* turun (`0,7582` $\rightarrow$ `0,7503`), *Balanced Accuracy* turun (`0,5866` $\rightarrow$ `0,5631`), dan *Recall* turun (`0,2455` $\rightarrow$ `0,1909`; `FN` naik dari `166` menjadi `178`).
   - Terjadi **efek *leveling down***: kesenjangan metrik menyempit terutama karena *TPR* `Perempuan (0)` **turun** dari `0,2809` menjadi `0,2135` (Selection Rate turun `0,1582` $\rightarrow$ `0,1248`), sementara *TPR* `Laki-laki (1)` **tetap tidak berubah** di `0,0952` (`FNR = 0,9048`). Jadi, DPD dan EOD yang lebih kecil **tidak** berarti hasilnya lebih adil secara substantif.
4. **Alasan Penundaan `ExponentiatedGradient`:**
   Berdasarkan hasil PoC di atas, `ExponentiatedGradient` tetap **ditunda (*deferred*)** karena masalah utamanya adalah keterbatasan fitur informasi (bukan algoritma optimasi), dan penambahan batasan paritas lebih ketat berisiko menurunkan *recall* lebih jauh lagi sambil menambah kompleksitas prediktor acak.

---

## 5. Daftar Batasan Metodologis (Wajib Dicantumkan di Laporan IEEE)

1. `Scholarship holder` adalah **status historis**, bukan kelayakan objektif yang terverifikasi.
2. Penjelasan mengenai ketiadaan fitur pendapatan dan dugaan fitur proksi bersifat **hipotetis / belum teruji secara kausal**.
3. Urutan waktu pencatatan seluruh fitur pra-pendaftaran relatif terhadap keputusan beasiswa pada dataset asli tidak sepenuhnya terdokumentasi.
4. Ukuran subkelompok pada data uji (`n = 885`) mendukung audit **deskriptif**, bukan stabilitas inferensial jangka panjang ataupun bukti diskriminasi hukum.
5. Penurunan DPD/EOD tidak menjamin keadilan substantif (terbukti dari efek *leveling down*) dan bukan merupakan sertifikasi syariah.
