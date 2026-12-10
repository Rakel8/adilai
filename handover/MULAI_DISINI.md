# Mulai di Sini — Paket Serah Terima Akademik AdilAI

Selamat datang di paket serah terima (*handover*) akademik proyek **AdilAI** untuk mata kuliah **ICT dan Islam** (Program Studi Teknik Informatika, Tahun Akademik 2026/2027). Paket ini disusun agar seluruh anggota kelompok dapat memahami proyek secara utuh—tanpa harus membaca seluruh kode Python—serta dapat segera menyusun proposal, kajian etika Islam, laporan ilmiah IEEE, dokumentasi pengguna, dan video demonstrasi.

> **Status Pengembangan Aplikasi:** Pengembangan perangkat lunak **AdilAI telah dibekukan (*frozen*)** setelah melalui validasi teknis, pengujian otomatis (`12 passed`), tinjauan eksternal, dan inspeksi visual manual seluruh 5 tab dasbor. Perubahan kode selanjutnya dibatasi hanya untuk perbaikan bug nyata, koreksi akurasi akademik, atau pemenuhan syarat wajib tugas besar.

---

## 1. Penjelasan Singkat Proyek AdilAI

- **Topik Resmi:** Topik B — *Sistem Audit dan Mitigasi Bias Algoritma pada Layanan Finansial / Akademik*.
- **Studi Kasus:** Audit bias algoritma klasifikasi (**Logistic Regression**) yang dilatih mereproduksi pola status penerima beasiswa historis (`Scholarship holder`) pada dataset publik pendidikan tinggi **UCI #697** (*Predict Students' Dropout and Academic Success*), disertai mitigasi *pre-processing* **Reweighing** (Kamiran & Calders, 2012).
- **Platform:** Dasbor web lokal **Streamlit** berbahasa Indonesia dengan 5 tab.
- **Batasan Konseptual Wajib:**
  - `Scholarship holder` adalah **status penerima beasiswa historis**, bukan bukti kelayakan mahasiswa yang terverifikasi secara objektif.
  - AdilAI adalah **purwarupa edukatif dan alat audit**, **bukan** penentu kelayakan beasiswa otomatis, **bukan** bukti diskriminasi hukum, dan **tidak** mengeluarkan sertifikasi kepatuhan syariah.

---

## 2. Panduan Navigasi Paket Serah Terima

Baca berkas-berkas berikut secara berurutan (semua tautan bersifat mandiri di dalam paket ini):

| No. | Berkas | Isi Utama & Kegunaan | Target Pembaca Utama |
| :---: | :--- | :--- | :--- |
| **1** | [`MULAI_DISINI.md`](MULAI_DISINI.md) | Peta paket, status proyek, peran 3 anggota, & daftar luaran wajib. | Semua anggota |
| **2** | [`RINGKASAN_PROYEK.md`](RINGKASAN_PROYEK.md) | Latar belakang, tujuan, arsitektur, alur sistem, & penjelasan istilah teknis. | Semua anggota |
| **3** | [`METODOLOGI_DAN_HASIL.md`](METODOLOGI_DAN_HASIL.md) | Konfigurasi eksperimen, metrik terukur, *leveling down*, batasan, & tabel siap adaptasi untuk IEEE. | Anggota 1, 2, & 3 |
| **4** | [`LANDASAN_ETIKA_ISLAM.md`](LANDASAN_ETIKA_ISLAM.md) | Penjelasan 5 prinsip etika Islam, kaitan ke kode & temuan aktual, serta daftar dalil yang perlu diverifikasi. | Anggota 2 (& Anggota 3) |
| **5** | [`PANDUAN_PROPOSAL_DAN_IEEE.md`](PANDUAN_PROPOSAL_DAN_IEEE.md) | Ekstraksi aturan proposal & laporan IEEE (8–12 hlm), kerangka tulisan, & daftar bagian yang masih `TBD`. | Anggota 2 & 3 |
| **6** | [`PANDUAN_DEMO_DAN_TESTING.md`](PANDUAN_DEMO_DAN_TESTING.md) | Cara instalasi & menjalankan dasbor, *checklist* uji pengguna, alur video 7–10 menit, & bank tanya jawab sidang. | Anggota 3 & Semua anggota |
| **7** | [`REFERENSI.md`](REFERENSI.md) | Daftar rujukan akademik, teknis, dataset, dan Islam beserta status verifikasinya. | Semua anggota |
| **8** | [`Panduan_Tugas_Besar_ICT_dan_Islam.docx`](Panduan_Tugas_Besar_ICT_dan_Islam.docx) | Salinan panduan resmi tugas besar dari dosen/program studi. | Semua anggota |

---

## 3. Usulan Pembagian Tanggung Jawab (3 Anggota)

Menggabungkan 4 peran pada panduan resmi (Bab 2.1) ke dalam **3 usulan pembagian tanggung jawab anggota** (identitas anggota dan kontribusi yang belum dilaksanakan tetap ditandai `TBD`):

| Anggota | Identitas | Tanggung Jawab yang Diusulkan |
| :--- | :---: | :--- |
| **Anggota 1** | `TBD` | Koordinasi proyek, pengembangan aplikasi (`src/`, `app.py`), pemodelan *machine learning*, pengujian teknis (`pytest`), serta penyediaan materi teknis untuk laporan IEEE. |
| **Anggota 2** | `TBD` | Riset etika Islam, verifikasi rujukan keagamaan (Al-Qur'an, Hadis, *Qawaid Fiqhiyyah*), penyusunan proposal proyek, serta penulisan laporan ilmiah IEEE secara kolaboratif bersama Anggota 3 (memakai materi teknis dari Anggota 1). |
| **Anggota 3** | `TBD` | Dokumentasi aplikasi (`README.md`), pengujian dari sisi pengguna (*user-facing testing*), penyuntingan video demonstrasi, serta penulisan laporan ilmiah IEEE secara kolaboratif bersama Anggota 2 (memakai materi teknis dari Anggota 1). |
| **Seluruh Anggota** | `TBD` | Penjelasan dalam video demonstrasi (7–10 menit) dan presentasi akhir / tanya jawab (*Gelar Karya*). |

---

## 4. Ringkasan Luaran Wajib & Bobot Penilaian Resmi

Berdasarkan [`Panduan_Tugas_Besar_ICT_dan_Islam.docx`](Panduan_Tugas_Besar_ICT_dan_Islam.docx):

### 4.1 Luaran Wajib yang Masih Harus Diselesaikan Kelompok
| Luaran / Milestone | Target Waktu Resmi | Status Saat Ini |
| :--- | :---: | :--- |
| **Milestone 1: Proposal Proyek** | Minggu ke-9 (Tanggal: `TBD`) | **Belum dibuat** (gunakan [`PANDUAN_PROPOSAL_DAN_IEEE.md`](PANDUAN_PROPOSAL_DAN_IEEE.md)) |
| **Milestone 2: Progress Review & Demo** | Minggu ke-12 (Tanggal: `TBD`) | Aplikasi dasar sudah siap (`frozen`); materi presentasi progres belum dibuat |
| **Repositori Kode Publik/Kampus** | Sebelum pengumpulan akhir | Belum dipublikasikan ke GitHub/GitLab |
| **Laporan Ilmiah Format IEEE (8–12 hlm)** | Minggu ke-15 (Tanggal: `TBD`) | **Belum ditulis** (gunakan [`METODOLOGI_DAN_HASIL.md`](METODOLOGI_DAN_HASIL.md) & [`LANDASAN_ETIKA_ISLAM.md`](LANDASAN_ETIKA_ISLAM.md)) |
| **Video Presentasi & Demo (7–10 mnt, ≥1080p)** | Minggu ke-15 (Tanggal: `TBD`) | **Belum direkam** (gunakan [`PANDUAN_DEMO_DAN_TESTING.md`](PANDUAN_DEMO_DAN_TESTING.md)) |
| **Lembar Pernyataan Kontribusi & Transparansi AI** | Minggu ke-15 (Bab 7.2) | Draf templat ada di `README.md`; perlu diisi & disahkan oleh 3 anggota (`TBD`) |

### 4.2 Rubrik Penilaian Resmi (Bab 6)
- **Fungsionalitas & Kualitas Teknis:** `35%`
- **Integrasi Etika & Syariah (eksplisit di kode + dalil valid):** `30%`
- **Dokumentasi & Laporan Ilmiah (IEEE 8–12 hlm):** `20%`
- **Presentasi & Respon Akademik (video 7–10 mnt + tanya jawab):** `15%`
- **Integritas Akademik (*Al-Shidq*, Bab 7):** Dilarang keras memalsukan hasil pengujian, melakukan plagiarisme kode, atau memalsukan rujukan ayat/hadis (sanksi: nilai **E** bagi seluruh anggota).
