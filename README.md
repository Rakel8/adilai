# AdilAI — Audit dan Mitigasi Bias Algoritma pada Layanan Akademik

**AdilAI** adalah dasbor web interaktif berbasis **Streamlit** berbahasa Indonesia yang dirancang sebagai instrumen penelitian akademik untuk mengaudit dan memitigasi bias algoritma klasifikasi pada pola alokasi beasiswa historis. Proyek ini dikembangkan untuk mata kuliah **ICT dan Islam** (**Topik B**: *Sistem Audit dan Mitigasi Bias Algoritma pada Layanan Finansial / Akademik*) dengan menggabungkan evaluasi keadilan komputasional (*Demographic Parity Difference* dan *Equalized Odds Difference*), mitigasi *pre-processing* **Reweighing**, serta refleksi etika Islam yang terintegrasi langsung di dalam kode.

> **Batasan Penggunaan Edukatif:** AdilAI adalah purwarupa edukatif untuk audit pola historis (`Scholarship holder` pada UCI #697), bukan sistem penentu kelayakan beasiswa otomatis. Variabel target merepresentasikan status penerima beasiswa historis, bukan kelayakan kebutuhan atau prestasi yang terverifikasi secara objektif. Metrik keadilan dalam aplikasi ini tidak membuktikan diskriminasi hukum dan bukan merupakan sertifikasi kepatuhan syariah.

---

## 1. Aplikasi Langsung

- **Aplikasi Web Langsung:** https://adilai.streamlit.app/
- **Repositori GitHub:** https://github.com/Rakel8/adilai

---

## 2. Latar Belakang dan Tujuan

Model *machine learning* yang dilatih dari data historis institusi pendidikan dapat mewarisi ketimpangan antar-kelompok demografis meskipun atribut sensitif seperti `Gender` tidak dimasukkan sebagai fitur input. AdilAI dibangun untuk mendemonstrasikan audit bias secara transparan dan reprodusibel dengan tiga tujuan utama:

1. Mengevaluasi kinerja dan disparitas antar-kelompok pada model **Logistic Regression** yang dilatih mereproduksi status `Scholarship holder` historis menggunakan fitur pra-pendaftaran dari dataset publik **UCI #697**.
2. Menguji efektivitas dan pertukaran (*trade-off*) mitigasi *pre-processing* **Reweighing** (Kamiran & Calders, 2012) pada data uji yang sama, termasuk mendeteksi secara jujur dampak *leveling down*.
3. Menghubungkan hasil evaluasi empiris secara eksplisit dengan prinsip etika Islam (*Al-'Adl*, *Al-Musawah*, *Hifz al-Mal*, *La Dharar wa la Dhirar*, serta *Amanah* dan *Al-Shidq*) melalui peringatan berbasis metrik aktual.

---

## 3. Fitur Aplikasi

Dasbor AdilAI terdiri atas lima tab utama berbahasa Indonesia dengan antarmuka bergaya riset editorial:

1. **Ringkasan:** Menyajikan gambaran umum eksperimen, tiga blok metrik ringkas (total observasi, perubahan DPD, perubahan EOD), grafik perbandingan Baseline vs. Reweighing, catatan kritis *leveling down*, serta peringatan penggunaan edukatif.
2. **Eksplorasi Dataset:** Menampilkan informasi asal dan lisensi UCI #697, statistik kelengkapan data, distribusi historis per subkelompok (`Gender` sebagai atribut utama, serta `Displaced` dan `Age Group` sebagai analisis sekunder), daftar 14 fitur pra-pendaftaran, dan tabel kolom yang dikecualikan untuk mencegah kebocoran data.
3. **Evaluasi Model:** Menyajikan metrik evaluasi model Baseline Logistic Regression pada data uji (`Accuracy`, `Balanced Accuracy`, `Precision`, `Recall`, `F1`), *Confusion Matrix*, peringatan keandalan saat *recall* rendah, serta grafik 12 koefisien fitur terbesar (sebagai asosiasi linear non-kausal).
4. **Audit dan Mitigasi Bias:** Membandingkan model Baseline dan Reweighing secara berdampingan untuk `Gender` (atribut target mitigasi) serta audit sekunder *read-only* pada `Displaced` dan `Age Group`, lengkap dengan rincian *Selection Rate*, *TPR*, *FPR*, *FNR* per subkelompok, peringatan *leveling down*, dan tabel bobot pelatihan $W(a, y)$.
5. **Etika Islam dan Batasan Metodologis:** Menampilkan observasi dan peringatan etika yang dihitung secara dinamis dari metrik aktual menggunakan ambang heuristik demonstrasi (bukan sertifikasi syariah), tabel rujukan primer terverifikasi, daftar batasan metodologis, serta tombol unduh ringkasan audit berformat Markdown.

---

## 4. Metodologi Penelitian

- **Dataset:** *Predict Students' Dropout and Academic Success* (UCI ML Repository ID `697`), terdiri atas `4.424` catatan mahasiswa dan `37` kolom tanpa nilai hilang maupun baris duplikat.
- **Seleksi Fitur & Pencegahan Kebocoran:** Sebanyak `14` fitur pra-pendaftaran digunakan (`4` numerik: `Application order`, `Previous qualification (grade)`, `Admission grade`, `Age at enrollment`; `10` kategorikal: `Application mode`, `Course`, `Daytime/evening attendance`, `Previous qualification`, `Mother's qualification`, `Father's qualification`, `Mother's occupation`, `Father's occupation`, `Educational special needs`, `Displaced`). Seluruh kolom pasca-pendaftaran (`Target`, 12 kolom nilai/SKS semester 1–2, `Debtor`, `Tuition fees up to date`), indikator makroekonomi (`Unemployment rate`, `Inflation rate`, `GDP`), dan atribut demografi lain (`Nacionality`, `International`, `Marital Status`) dikecualikan. Atribut `Gender` dikeluarkan dari fitur input model dan disimpan terpisah untuk audit serta mitigasi.
- **Pembagian Data & Preprocessing:** Pembagian terstratifikasi tetap `80/20` (`random_state=42`) menghasilkan `3.539` data latih (`24,84%` penerima historis) dan `885` data uji (`24,86%` penerima historis; `569` Perempuan, `316` Laki-laki). `StandardScaler` dan `OneHotEncoder(handle_unknown="ignore")` hanya di-*fit* pada data latih (`195` fitur terkode).
- **Model & Mitigasi:** Model Baseline menggunakan `LogisticRegression(max_iter=1000, random_state=42)`. Mitigasi menggunakan **Reweighing** (Kamiran & Calders, 2012) yang menghitung bobot $W(a, y) = \frac{P(A=a)\,P(Y=y)}{P(A=a, Y=y)}$ khusus pada data latih (`A=0, Y=0: 1.0733`; `A=0, Y=1: 0.8288`; `A=1, Y=0: 0.8876`; `A=1, Y=1: 1.6210`; rata-rata `1.0000`) lalu melatih ulang Logistic Regression dengan `sample_weight`.
- **Metrik Evaluasi:** Kinerja dievaluasi dengan *Accuracy*, *Balanced Accuracy*, *Precision*, *Recall*, dan *F1*; keadilan dievaluasi dengan **Demographic Parity Difference (DPD)** dan **Equalized Odds Difference (EOD)** melalui Fairlearn tanpa mengganti metrik tak terdefinisi dengan nol secara diam-diam.

---

## 5. Hasil Eksperimen

Hasil berikut dihitung langsung pada data uji yang sama (`n = 885`, `Gender` di luar fitur input) dan konsisten dengan bukti eksperimen pada [`experiments/poc_results.json`](experiments/poc_results.json):

### Perbandingan Keseluruhan (Atribut Utama: `Gender`)

| Model | Accuracy | Balanced Accuracy | Precision | Recall | F1 | DPD (`Gender`) | EOD (`Gender`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Baseline Logistic Regression** | `0.7582` | `0.5866` | `0.5294` | `0.2455` | `0.3354` | `0.1202` | `0.1857` |
| **Reweighed Logistic Regression** | `0.7503` | `0.5631` | `0.4941` | `0.1909` | `0.2754` | `0.0805` | `0.1182` |

### Rincian Subkelompok `Gender` & Temuan *Leveling Down*

| Model | Subkelompok (`n`) | Selection Rate | TPR (Recall) | FPR | FNR | Accuracy |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Baseline** | `Perempuan (0)` (`569`) | `0.1582` | `0.2809` | `0.1023` | `0.7191` | `0.7047` |
| **Baseline** | `Laki-laki (1)` (`316`) | `0.0380` | `0.0952` | `0.0292` | `0.9048` | `0.8544` |
| **Reweighed** | `Perempuan (0)` (`569`) | `0.1248` | `0.2135` | `0.0844` | `0.7865` | `0.6960` |
| **Reweighed** | `Laki-laki (1)` (`316`) | `0.0443` | `0.0952` | `0.0365` | `0.9048` | `0.8481` |

- **Pertukaran Kinerja dan Keadilan:** Reweighing menurunkan DPD sebesar `33,0%` (`0.1202` → `0.0805`) dan EOD sebesar `36,3%` (`0.1857` → `0.1182`), tetapi menurunkan *Balanced Accuracy* (`0.5866` → `0.5631`) dan *Recall* (`0.2455` → `0.1909`; *False Negative* meningkat dari `166` menjadi `178`).
- **Efek *Leveling Down*:** Penyempitan disparitas terjadi terutama karena *TPR* `Perempuan (0)` turun dari `0.2809` ke `0.2135`, sementara *TPR* `Laki-laki (1)` tetap di `0.0952`.
- **Audit Sekunder (*Read-Only*, Mitigasi Dioptimalkan untuk `Gender`):** Pada `Displaced`, DPD berubah dari `0.0456` → `0.0152` dan EOD `0.0518` → `0.0339`. Pada `Age Group` (`<=20` vs. `>20`), DPD berubah dari `0.1576` → `0.1345` dan EOD `0.2340` → `0.1642`.

---

## 6. Integrasi Etika Islam

Modul [`src/ethics.py`](src/ethics.py) mengoperasionalkan lima prinsip etika Islam sebagai observasi dan peringatan dinamis berbasis metrik aktual:

- **Al-'Adl (Keadilan Komparatif):** Audit DPD dan EOD secara berdampingan dengan pengingat bahwa disparitas lebih kecil belum otomatis berarti adil secara substantif (QS. An-Nahl 16:90; QS. An-Nisa 4:135; QS. Al-Ma'idah 5:8).
- **Al-Musawah (Kesetaraan Martabat):** Transparansi kinerja per subkelompok dan deteksi otomatis *leveling down* (QS. Al-Hujurat 49:13; HR. Muslim no. 2564c).
- **Hifz al-Mal (Akses Dukungan Pendidikan):** Refleksi atas perubahan jumlah *False Negative* (`166` → `178`) agar penyempitan metrik tidak dicapai dengan menekan cakupan prediksi positif secara menyeluruh (QS. Al-Hashr 59:7; *Maqashid Syariah* Al-Ghazali & Al-Shatibi).
- **La Dharar wa la Dhirar (Pencegahan Bahaya):** Peringatan risiko bahaya ketika *Recall* rendah (`< 0.50`), *Balanced Accuracy* rendah (`< 0.65`), atau *FNR* tinggi (`> 0.50`), yang menegaskan bahwa model tidak layak dijadikan pengambil keputusan otomatis (Hadis ke-32 *Al-Arba'in an-Nawawiyyah*; *Majallat al-Ahkam al-'Adliyyah* Pasal 20 *Al-dhararu yuzal*; *Dar' al-mafasid muqaddam 'ala jalb al-mashalih*).
- **Amanah & Al-Shidq (Kejujuran Ilmiah):** Pengungkapan jujur atas metrik yang tidak menguntungkan, asal data, dan batasan kausal (QS. An-Nisa 4:58).

Seluruh ambang peringatan dalam kode bersifat **heuristik demonstrasi**, bukan ketentuan fikih ataupun sertifikasi kepatuhan syariah.

---

## 7. Tumpukan Teknologi

- **Bahasa & Runtime:** Python `3.13` (terverifikasi pada `Python 3.13.0`)
- **Pemodelan & Pengolahan Data:** `scikit-learn==1.10.0`, `pandas==3.1.2`, `numpy==2.5.5`
- **Audit Keadilan:** `fairlearn==0.15.0`
- **Antarmuka & Visualisasi:** `streamlit==1.68.0`, `plotly==7.2.0`
- **Pengujian Otomatis:** `pytest==9.2.0`

---

## 8. Struktur Repositori

```text
.
├── app.py                              # Aplikasi dasbor Streamlit 5 tab (Bahasa Indonesia)
├── .streamlit/config.toml              # Konfigurasi tema editorial Streamlit
├── requirements.txt                    # Dependensi terverifikasi (Python 3.13)
├── pyproject.toml                      # Konfigurasi pytest
├── data/raw/uci_697.csv                # Dataset UCI #697 (CC BY 4.0, tanpa modifikasi)
├── src/
│   ├── __init__.py
│   ├── data_loader.py                  # Validasi skema, 14 fitur pra-pendaftaran, split 80/20 tetap
│   ├── modeling.py                     # Pipeline preprocessing + Logistic Regression
│   ├── mitigation.py                   # Kamiran & Calders (2012) Reweighing (data latih saja)
│   ├── fairness.py                     # Evaluasi metrik, DPD, EOD, penanganan metrik tak terdefinisi
│   └── ethics.py                       # Observasi etika Islam berbasis metrik & rujukan terverifikasi
├── experiments/
│   ├── poc_validation.py               # Skrip bukti eksperimen (reprodusibel)
│   └── poc_results.json                # Output hasil eksperimen terverifikasi
├── tests/
│   └── test_adilai.py                  # 12 pengujian otomatis (unit, reproduksi, & AppTest)
├── handover/                           # 7 dokumen panduan akademik berbahasa Indonesia
│   ├── MULAI_DISINI.md
│   ├── RINGKASAN_PROYEK.md
│   ├── METODOLOGI_DAN_HASIL.md
│   ├── LANDASAN_ETIKA_ISLAM.md
│   ├── PANDUAN_PROPOSAL_DAN_IEEE.md
│   ├── PANDUAN_DEMO_DAN_TESTING.md
│   └── REFERENSI.md
├── research/
│   ├── FEASIBILITY_REPORT.md
│   ├── DATASET_VALIDATION.md
│   └── TECHNICAL_VALIDATION.md
└── planning/
    └── PROJECT_PLAN.md
```

---

## 9. Instalasi dan Penggunaan

Prasyarat: **Python 3.13**.

```powershell
# 1. Klon repositori
git clone https://github.com/Rakel8/adilai.git
cd adilai

# 2. Buat dan aktifkan virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi
pip install -r requirements.txt

# 4. Jalankan dasbor Streamlit secara lokal
streamlit run app.py
```

Pada macOS/Linux, aktifkan lingkungan virtual dengan `source .venv/bin/activate`. Setelah `streamlit run app.py` dijalankan, buka URL lokal yang ditampilkan terminal (bawaan: `http://localhost:8501`).

### Menyiapkan Ulang Dataset (Jika Berkas CSV Tidak Tersedia)
Berkas [`data/raw/uci_697.csv`](data/raw/uci_697.csv) sudah disertakan di repositori. Jika perlu mengunduh ulang langsung dari sumber resmi UCI:

```powershell
New-Item -ItemType Directory -Force -Path data/raw | Out-Null
Invoke-WebRequest -Uri "https://archive.ics.uci.edu/static/public/697/data.csv" -OutFile "data/raw/uci_697.csv"
Get-FileHash data/raw/uci_697.csv -Algorithm SHA256
```

Atau dengan `curl`:

```bash
mkdir -p data/raw
curl -L "https://archive.ics.uci.edu/static/public/697/data.csv" -o data/raw/uci_697.csv
```

Nilai verifikasi yang diharapkan: ukuran `495.642` byte, dimensi `4.424 × 37` (`0` nilai hilang), dan `SHA-256: a1b1a6531bbb93a5c7fdf0093b47172776652a4ffb12342fb79655c85b74801b`. Jika tautan CSV langsung tidak tersedia, arsip ZIP resmi tersedia di `https://archive.ics.uci.edu/static/public/697/predict+students+dropout+and+academic+success.zip`.

---

## 10. Pengujian Otomatis

Jalankan seluruh suite pengujian dari root repositori:

```powershell
pytest -v
```

Suite [`tests/test_adilai.py`](tests/test_adilai.py) mencakup **12 pengujian otomatis** yang memverifikasi:
- Validasi skema dataset, 14 fitur pra-pendaftaran bebas kebocoran, serta penanganan berkas hilang atau target tidak valid.
- Determinisme pembagian data latih/uji (`80/20`, `random_state=42`).
- Rumus Kamiran & Calders Reweighing pada fixture terhitung manual, invarian rata-rata bobot `1.0`, dan penanganan sel subkelompok kosong.
- Perhitungan metrik keadilan pada fixture manual serta pelestarian nilai `None` (tidak mengganti metrik tak terdefinisi dengan `0.0`).
- Reproduksi metrik [`experiments/poc_results.json`](experiments/poc_results.json) dalam batas toleransi numerik `1e-4`.
- Logika peringatan etika berbasis metrik dan ketiadaan sertifikasi syariah numerik.
- Startup aplikasi Streamlit dan interaksi kelima tab melalui `streamlit.testing.v1.AppTest`.

---

## 11. Dokumentasi Akademik

Repositori ini menyertakan dokumentasi lengkap untuk mendukung penyusunan proposal, laporan ilmiah IEEE, dan presentasi akademik:

- **Panduan Akademik (Bahasa Indonesia):** Mulai dari [`handover/MULAI_DISINI.md`](handover/MULAI_DISINI.md), yang terhubung ke [`RINGKASAN_PROYEK.md`](handover/RINGKASAN_PROYEK.md), [`METODOLOGI_DAN_HASIL.md`](handover/METODOLOGI_DAN_HASIL.md), [`LANDASAN_ETIKA_ISLAM.md`](handover/LANDASAN_ETIKA_ISLAM.md), [`PANDUAN_PROPOSAL_DAN_IEEE.md`](handover/PANDUAN_PROPOSAL_DAN_IEEE.md), [`PANDUAN_DEMO_DAN_TESTING.md`](handover/PANDUAN_DEMO_DAN_TESTING.md), dan [`REFERENSI.md`](handover/REFERENSI.md).
- **Laporan Riset & Validasi:** [`research/FEASIBILITY_REPORT.md`](research/FEASIBILITY_REPORT.md), [`research/DATASET_VALIDATION.md`](research/DATASET_VALIDATION.md), [`research/TECHNICAL_VALIDATION.md`](research/TECHNICAL_VALIDATION.md), serta [`planning/PROJECT_PLAN.md`](planning/PROJECT_PLAN.md).
- **Catatan Transparansi Akademik:** Dokumentasi rinci mengenai kontribusi dan transparansi penggunaan alat bantu AI (sesuai ketentuan pelaporan mata kuliah) disiapkan secara terpisah untuk dilampirkan pada laporan akademik resmi.

---

## 12. Batasan Metodologis

1. **Status Historis Bukan Kelayakan Objektif:** Kolom `Scholarship holder` hanya merekam riwayat penerimaan beasiswa pada institusi asal, bukan kelayakan kebutuhan atau prestasi yang terverifikasi.
2. **Penjelasan Ketiadaan Pendapatan dan Proksi Bersifat Hipotetis:** Ketiadaan variabel pendapatan rumah tangga dapat berkontribusi pada rendahnya *recall*, dan fitur seperti `Course` atau pekerjaan orang tua dapat berperan sebagai proksi `Gender`, tetapi kedua mekanisme kausal tersebut belum dibuktikan secara empiris dalam proyek ini.
3. **Ketidakpastian Urutan Waktu Fitur:** Fitur pasca-semester yang jelas bocor telah dihapus, namun urutan waktu pencatatan seluruh atribut pendaftaran relatif terhadap keputusan beasiswa pada dataset asli tidak sepenuhnya terdokumentasi.
4. **Cakupan Deskriptif:** Ukuran subkelompok pada data uji (`n = 885`) mendukung audit keadilan deskriptif, bukan stabilitas statistik inferensial ataupun pembuktian diskriminasi hukum.
5. **Metrik Lebih Kecil Tidak Menjamin Keadilan Substantif:** Penurunan DPD dan EOD dapat dicapai lewat *leveling down* (menurunkan *TPR* kelompok dengan deteksi lebih tinggi tanpa memperbaiki kelompok dengan deteksi lebih rendah).

---

## 13. Lisensi dan Atribusi Dataset

Status lisensi dipisahkan secara tegas antara kode sumber aplikasi dan dataset eksternal:

- **Kode Sumber Aplikasi AdilAI (`app.py`, `src/`, `tests/`, `experiments/`, dan dokumentasi):** Tidak menggunakan lisensi perangkat lunak sumber terbuka tambahan untuk saat ini (*no additional software license for now*). Hak cipta tetap berada pada penulis proyek untuk keperluan akademik.
- **Dataset Eksternal ([`data/raw/uci_697.csv`](data/raw/uci_697.csv)):** *Predict Students' Dropout and Academic Success* (UCI Machine Learning Repository ID `697`), karya Valentim Realinho, Jorge Machado, Luís Baptista, dan Mónica Vieira Martins (2022), Polytechnic Institute of Portalegre, Portugal. Sumber resmi: https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success. Dilisensikan secara independen di bawah Creative Commons Attribution 4.0 International ([`CC BY 4.0`](https://creativecommons.org/licenses/by/4.0/)) dan didistribusikan ulang tanpa modifikasi dengan atribusi penuh.
