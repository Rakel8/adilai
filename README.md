# AdilAI — Audit dan Mitigasi Bias Algoritma pada Layanan Akademik

Purwarupa dasbor **Streamlit** berbahasa Indonesia untuk mata kuliah **ICT dan Islam** (**Topik B**: *Sistem Audit dan Mitigasi Bias Algoritma pada Layanan Finansial / Akademik*). Studi kasus menggunakan dataset historis pendidikan tinggi **UCI #697** dengan model **Logistic Regression** dan mitigasi pre-processing **Reweighing** (Kamiran & Calders, 2012).

> **Peringatan Penggunaan Edukatif:** AdilAI adalah purwarupa edukatif untuk mengaudit pola alokasi beasiswa historis (`Scholarship holder`). Sistem ini **bukan penentu kelayakan beasiswa otomatis**, **tidak menentukan kelayakan mahasiswa secara objektif**, **tidak membuktikan diskriminasi hukum historis**, dan **tidak memberikan sertifikasi kepatuhan syariah**.

> **Status Pengembangan (*Development Freeze*):** Implementasi aplikasi AdilAI telah dibekukan (*frozen*) setelah tinjauan eksternal dan inspeksi visual manual Fase 3–4. Perubahan kode di masa mendatang dibatasi hanya untuk perbaikan bug nyata, koreksi akurasi akademik, atau pemenuhan kewajiban tugas besar.

> **Untuk Anggota Kelompok (Dokumentasi Akademik):** Mulai membaca paket serah terima akademik lengkap (7 dokumen berbahasa Indonesia untuk penyusunan proposal, telaah etika Islam, laporan IEEE, pengujian pengguna, dan video demo) di [**`handover/MULAI_DISINI.md`**](handover/MULAI_DISINI.md).

---

## 1. Atribusi Dataset & Lisensi

- **Dataset:** *Predict Students' Dropout and Academic Success* (UCI Machine Learning Repository ID `697`)
- **Penulis:** Valentim Realinho, Jorge Machado, Luís Baptista, & Mónica Vieira Martins (2022), Polytechnic Institute of Portalegre, Portugal
- **Tautan Resmi:** https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success
- **Lisensi Dataset:** Creative Commons Attribution 4.0 International ([`CC BY 4.0`](https://creativecommons.org/licenses/by/4.0/)) — mengizinkan redistribusi dengan atribusi kepada pencipta asli di atas.
- **Lokasi Lokal:** [`data/raw/uci_697.csv`](data/raw/uci_697.csv) (`4.424` baris, `37` kolom, `0` nilai hilang; disertakan tanpa modifikasi dengan atribusi `CC BY 4.0`).

### Memperoleh & Menyiapkan Dataset Secara Reprodusibel
Jika berkas `data/raw/uci_697.csv` belum tersedia secara lokal, unduh langsung dari repositori resmi UCI:

```powershell
# PowerShell (Windows)
New-Item -ItemType Directory -Force -Path data/raw | Out-Null
Invoke-WebRequest -Uri "https://archive.ics.uci.edu/static/public/697/data.csv" -OutFile "data/raw/uci_697.csv"

# Verifikasi ukuran (495642 byte), SHA-256, dan dimensi (4424 x 37)
Get-FileHash data/raw/uci_697.csv -Algorithm SHA256
python -c "import pandas as pd; df = pd.read_csv('data/raw/uci_697.csv'); print(df.shape, df.isna().sum().sum())"
```

Atau menggunakan `curl` (lintas platform):

```bash
mkdir -p data/raw
curl -L "https://archive.ics.uci.edu/static/public/697/data.csv" -o data/raw/uci_697.csv
```

Jika tautan `data.csv` tidak tersedia sementara waktu, unduh arsip ZIP resmi dari `https://archive.ics.uci.edu/static/public/697/predict+students+dropout+and+academic+success.zip`, ekstrak berkas CSV di dalamnya ke `data/raw/uci_697.csv`, dan pastikan pemisahnya koma (`,`) dengan `4.424` baris serta `37` kolom (`SHA256: a1b1a6531bbb93a5c7fdf0093b47172776652a4ffb12342fb79655c85b74801b`).

---

## 2. Struktur Proyek

```text
.
├── app.py                              # Aplikasi dasbor Streamlit 5 tab (Bahasa Indonesia)
├── .streamlit/config.toml              # Konfigurasi tema editorial Streamlit
├── requirements.txt                    # Dependensi terverifikasi (Python 3.13)
├── pyproject.toml                      # Konfigurasi pytest
├── data/raw/uci_697.csv                # Dataset UCI #697 (CC BY 4.0)
├── src/
│   ├── __init__.py
│   ├── data_loader.py                  # Validasi skema, 14 fitur pra-pendaftaran, split 80/20 tetap
│   ├── modeling.py                     # Pipeline preprocessing + Logistic Regression
│   ├── mitigation.py                   # Kamiran & Calders (2012) Reweighing (hanya data latih)
│   ├── fairness.py                     # Evaluasi metrik kinerja, DPD, EOD, & deteksi leveling-down
│   └── ethics.py                       # Observasi etika Islam berbasis metrik & rujukan terverifikasi
├── experiments/
│   ├── poc_validation.py               # Bukti eksperimen Fase 2 (dipertahankan apa adanya)
│   └── poc_results.json                # Output hasil PoC Fase 2
├── tests/
│   └── test_adilai.py                  # Suite pengujian otomatis pytest
├── handover/                           # 7 panduan akademik Bahasa Indonesia untuk anggota kelompok
│   ├── MULAI_DISINI.md                 # Titik awal navigasi paket akademik
│   ├── RINGKASAN_PROYEK.md
│   ├── METODOLOGI_DAN_HASIL.md
│   ├── LANDASAN_ETIKA_ISLAM.md
│   ├── PANDUAN_PROPOSAL_DAN_IEEE.md
│   ├── PANDUAN_DEMO_DAN_TESTING.md
│   └── REFERENSI.md
├── research/
│   ├── FEASIBILITY_REPORT.md           # Studi kelayakan Fase 1
│   ├── DATASET_VALIDATION.md           # Validasi dataset UCI #697 Fase 2
│   └── TECHNICAL_VALIDATION.md         # Validasi teknis & PoC Fase 2
└── planning/
    └── PROJECT_PLAN.md                 # Rencana arsitektur & implementasi final
```

*(Catatan: Berkas panduan tugas besar resmi dari dosen tidak disertakan pada repositori publik ini kecuali bila redistribusinya diizinkan secara eksplisit.)*

---

## 3. Instalasi & Menjalankan Secara Lokal

Prasyarat: **Python 3.13** (teruji pada Windows dengan `Python 3.13.0`).

```powershell
# 1. Buat dan aktifkan virtual environment terisolasi
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Pasang dependensi terverifikasi
pip install -r requirements.txt

# 3. Pastikan data/raw/uci_697.csv tersedia (sudah ada di repo; bila belum ada, ikuti langkah pada Bab 1)

# 4. Jalankan pengujian otomatis (12 tes)
pytest -v

# 5. Jalankan dasbor Streamlit AdilAI
streamlit run app.py
```

Untuk pengguna macOS/Linux, aktifkan virtual environment dengan `source .venv/bin/activate`, lalu jalankan perintah `pip`, `pytest`, dan `streamlit` yang sama. Setelah perintah terakhir dijalankan, buka URL lokal yang ditampilkan terminal (bawaan: `http://localhost:8501`).

---

## 4. Ringkasan Metrik Reproduksi (Test Set `n = 885`, `Gender` di Luar Fitur Input)

| Model | Accuracy | Balanced Accuracy | Precision | Recall | F1 | DPD (`Gender`) | EOD (`Gender`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Baseline Logistic Regression** | `0.7582` | `0.5866` | `0.5294` | `0.2455` | `0.3354` | `0.1202` | `0.1857` |
| **Reweighed Logistic Regression** | `0.7503` | `0.5631` | `0.4941` | `0.1909` | `0.2754` | `0.0805` | `0.1182` |

### Batasan Metodologis Utama
- **Status Historis $\neq$ Kelayakan Objektif:** Variabel `Scholarship holder` adalah riwayat penerima beasiswa, bukan verifikasi kelayakan objektif.
- **Ketiadaan Pendapatan & Proksi (Non-Kausal):** Ketiadaan data pendapatan rumah tangga dapat berkontribusi terhadap rendahnya *recall*, dan fitur seperti `Course` atau pekerjaan orang tua dapat bertindak sebagai proksi `Gender`, namun kedua mekanisme kausal tersebut belum dibuktikan secara empiris di sini.
- **Ketidakpastian Urutan Waktu Fitur:** Fitur pasca-semester yang jelas bocor telah dikeluarkan, tetapi urutan waktu pencatatan seluruh atribut pendaftaran relatif terhadap penetapan beasiswa tidak sepenuhnya terdokumentasi.
- **Cakupan Deskriptif:** Ukuran subkelompok (`Gender`, `Displaced`, `Age Group`) mendukung analisis keadilan deskriptif, bukan stabilitas inferensial.
- **Efek *Leveling Down*:** Penurunan DPD (`-33,0%`) dan EOD (`-36,3%`) terjadi karena TPR `Perempuan (0)` turun (`0.2809` $\rightarrow$ `0.2135`) sedangkan TPR `Laki-laki (1)` tetap (`0.0952`). Nilai DPD/EOD yang lebih kecil tidak berarti hasil lebih adil secara substantif.

---

## 5. Rencana Pembagian Peran Tim (3 Anggota) & Jadwal

Menggabungkan empat peran pada panduan tugas besar resmi mata kuliah *ICT dan Islam* (Bab 2.1; disimpan lokal di luar repositori publik) ke dalam **3 usulan pembagian tanggung jawab anggota** (identitas anggota dan tanggal milestone masih `TBD`):

| Anggota | Rencana Tanggung Jawab Utama | Identitas |
| :--- | :--- | :---: |
| **Anggota 1** | Koordinasi proyek, pengembangan aplikasi, pemodelan *machine learning*, serta pengujian teknis; penyediaan materi teknis untuk laporan IEEE. | `TBD` |
| **Anggota 2** | Riset etika Islam, verifikasi rujukan keagamaan, penyusunan proposal proyek, serta penulisan laporan ilmiah IEEE secara kolaboratif bersama Anggota 3 (menggunakan materi teknis dari Anggota 1). | `TBD` |
| **Anggota 3** | Dokumentasi aplikasi, pengujian dari sisi pengguna (*user-facing testing*), penyuntingan video demonstrasi, serta penulisan laporan ilmiah IEEE secara kolaboratif bersama Anggota 2 (menggunakan materi teknis dari Anggota 1). | `TBD` |
| **Seluruh Anggota** | Penjelasan lisan dalam video demonstrasi dan presentasi akhir (*Gelar Karya*). | `TBD` |

- **Milestone 1 (Minggu ke-9):** `TBD`
- **Milestone 2 (Minggu ke-12):** `TBD`
- **Milestone 3 (Minggu ke-15):** `TBD`

---

## 6. Draf Pernyataan Kontribusi & Transparansi Penggunaan AI (Bab 7.2)

> *Draf ini disiapkan sebagai templat keterbukaan akademik sesuai Bab 7.2 panduan tugas besar. Seluruh baris verifikasi manusia bersifat **rencana / belum diisi** dan wajib dilengkapi serta ditandatangani oleh anggota kelompok sebelum pengumpulan akhir.*

| Komponen / Tahapan | Penggunaan AI Generatif | Status Kontribusi & Verifikasi Anggota (`TBD`) |
| :--- | :--- | :--- |
| Riset kelayakan, validasi data & PoC (`research/`, `experiments/`) | Membantu penyusunan draf analisis dan skrip PoC | Menunggu verifikasi dan persetujuan anggota (`TBD`) |
| Implementasi kode & pengujian (`src/`, `app.py`, `tests/`) | Membantu refaktor modular dan penulisan unit test | Menunggu verifikasi akhir oleh anggota (`TBD`) |
| Telaah etika Islam & rujukan | Membantu penelusuran draf dan pemetaan prinsip | Menunggu verifikasi akhir ayat & hadis oleh Anggota 2 (`TBD`) |
| Proposal, laporan ilmiah IEEE & video demo | `Belum dimulai pada fase ini` | Rencana penulisan & produksi oleh anggota (`TBD`) |

- **Pernyataan Kejujuran (*Al-Shidq*):** Seluruh angka kinerja dan keadilan dalam kode serta dokumentasi dihasilkan langsung dari eksekusi skrip pada dataset UCI #697 tanpa fabrikasi data ataupun klaim rujukan fiktif.
- **Persetujuan Anggota (`TBD`):** Anggota 1 (`TBD`), Anggota 2 (`TBD`), Anggota 3 (`TBD`).

---

## 7. Lisensi Kode Sumber dan Dataset

Status lisensi dipisahkan secara tegas antara kode sumber aplikasi dan dataset eksternal:

- **Kode Sumber Aplikasi AdilAI (`app.py`, `src/`, `tests/`, `experiments/`, dokumentasi):** Tidak menggunakan lisensi perangkat lunak sumber terbuka tambahan untuk saat ini (*no additional software license for now*). Seluruh hak cipta tetap dimiliki oleh penulis/kelompok proyek untuk keperluan akademik mata kuliah *ICT dan Islam*.
- **Dataset Eksternal ([`data/raw/uci_697.csv`](data/raw/uci_697.csv)):** Dilisensikan secara independen oleh penciptanya (Valentim Realinho, Jorge Machado, Luís Baptista, & Mónica Vieira Martins, 2022) di bawah Creative Commons Attribution 4.0 International ([`CC BY 4.0`](https://creativecommons.org/licenses/by/4.0/)) dan didistribusikan ulang tanpa modifikasi dengan atribusi penuh sesuai ketentuan lisensi tersebut.
