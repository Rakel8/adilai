# Panduan Penyusunan Proposal dan Laporan Ilmiah IEEE

> **Catatan Penting:** Dokumen ini adalah **panduan penulisan dan pemetaan bahan sumber**, **bukan** naskah proposal ataupun makalah IEEE yang sudah selesai. Anggota 2 (`TBD`) dan Anggota 3 (`TBD`) menulis naskah akhir secara kolaboratif menggunakan materi teknis dari Anggota 1 (`TBD`).

---

## 1. Ketentuan Resmi dari Panduan Tugas Besar

Berdasarkan [`Panduan_Tugas_Besar_ICT_dan_Islam.docx`](Panduan_Tugas_Besar_ICT_dan_Islam.docx):

1. **Proposal Proyek — Milestone 1 (Minggu ke-9, Tanggal: `TBD`):**
   - Wajib memuat: latar belakang, rumusan masalah, arsitektur sistem, rancangan dataset, dan landasan syariat terkait (Bab 4.1).
2. **Laporan Ilmiah Proyek — Milestone 3 (Minggu ke-15, Tanggal: `TBD`):**
   - **Format:** IEEE / prosiding ilmiah (2 kolom).
   - **Panjang:** **`8–12 halaman`** (Bab 5.2).
   - **Isi Wajib:** Membedah metodologi komputasi, evaluasi matematis/fungsional, serta analisis reflektif etika Islam (Bab 5.2), menyajikan visualisasi arsitektur dan evaluasi performa yang presisi (Bab 6: bobot `20%`), dan disertai **Lembar Pernyataan Kontribusi & Transparansi Penggunaan AI** (Bab 7.2).

### Sumber Templat Resmi IEEE (Terverifikasi)
- **Halaman Templat Konferensi IEEE:** https://www.ieee.org/conferences/publishing/templates.html (menyediakan berkas Word `.docx` ukuran US Letter / A4 dan LaTeX `IEEEtran`).
- **IEEE Template Selector:** https://template-selector.ieee.org/
- *(Catatan: Periksa apakah dosen pengampu mensyaratkan kop/bahasa tertentu—Indonesia atau Inggris—pada templat IEEE tersebut.)*

---

## 2. Saran Struktur Proposal Proyek (Milestone 1 — Minggu ke-9)

| Bagian Proposal | Fokus Isi yang Disarankan | Bahan Pendukung di Paket Ini |
| :--- | :--- | :--- |
| **1. Halaman Judul & Identitas Tim** | Nama proyek (`AdilAI`), Topik B, daftar 3 anggota & peran, tanggal (`TBD`). | [`MULAI_DISINI.md`](MULAI_DISINI.md) (Bab 3) |
| **2. Latar Belakang & Rumusan Masalah** | Risiko bias historis pada seleksi akademik, kehati-hatian terhadap label historis, rumusan 3 pertanyaan riset. | [`RINGKASAN_PROYEK.md`](RINGKASAN_PROYEK.md) (Bab 1) |
| **3. Tujuan & Ruang Lingkup** | Audit Logistic Regression + Reweighing pada UCI #697 melalui dasbor Streamlit 5 tab; jelaskan apa yang di luar cakupan (*ExponentiatedGradient* ditunda). | [`RINGKASAN_PROYEK.md`](RINGKASAN_PROYEK.md) (Bab 2–3) |
| **4. Rancangan Dataset** | Sumber UCI #697 (`CC BY 4.0`, `4.424` baris), koreksi makna `Scholarship holder`, `14` fitur pra-pendaftaran vs. kolom bocor yang dibuang. | [`METODOLOGI_DAN_HASIL.md`](METODOLOGI_DAN_HASIL.md) (Bab 1–2) |
| **5. Rancangan Arsitektur Sistem** | Diagram alur modular (`src/` + `app.py`), metode Logistic Regression, DPD, EOD, dan Reweighing. | [`RINGKASAN_PROYEK.md`](RINGKASAN_PROYEK.md) (Bab 5–6) |
| **6. Landasan Etika Syariah** | Pemetaan *Al-'Adl*, *Al-Musawah*, *Hifz al-Mal*, *La Dharar wa la Dhirar*, dan *Amanah/Al-Shidq* + rujukan terverifikasi. | [`LANDASAN_ETIKA_ISLAM.md`](LANDASAN_ETIKA_ISLAM.md) |
| **7. Rencana Kerja & Pembagian Peran** | Pembagian tugas 3 anggota & jadwal Milestone 1–3 (`TBD`). | [`MULAI_DISINI.md`](MULAI_DISINI.md) (Bab 3–4) |

---

## 3. Saran Struktur Laporan Ilmiah IEEE (`8–12 Halaman`, Milestone 3)

Estimasi alokasi halaman di bawah ini bersifat **rekomendasi praktis** agar total panjang masuk rentang wajib `8–12` halaman:

| Bagian IEEE | Estimasi Panjang | Konten Utama yang Disarankan | Sumber Bahan di Paket Ini |
| :--- | :---: | :--- | :--- |
| **Title, Authors, Abstract & Keywords** | ~0,5 hlm | Ringkasan masalah, metode (`LogReg` + `Reweighing` pada UCI #697), hasil terukur utama, & refleksi etika. | [`RINGKASAN_PROYEK.md`](RINGKASAN_PROYEK.md) & [`METODOLOGI_DAN_HASIL.md`](METODOLOGI_DAN_HASIL.md) |
| **I. Pendahuluan (*Introduction*)** | ~1,0–1,5 hlm | Urgensi audit bias algoritma layanan akademik, klarifikasi `Scholarship holder` (status historis), kontribusi AdilAI. | [`RINGKASAN_PROYEK.md`](RINGKASAN_PROYEK.md) (Bab 1–2) |
| **II. Tinjauan Pustaka & Landasan Etika Islam** | ~1,5–2,0 hlm | Definisi matematis DPD, EOD, Reweighing (Kamiran & Calders, 2012), serta telaah 5 prinsip syariah & rujukan primer. | [`RINGKASAN_PROYEK.md`](RINGKASAN_PROYEK.md) (Bab 6), [`LANDASAN_ETIKA_ISLAM.md`](LANDASAN_ETIKA_ISLAM.md), [`REFERENSI.md`](REFERENSI.md) |
| **III. Metodologi & Arsitektur Sistem** | ~2,0–2,5 hlm | Deskripsi UCI #697, seleksi 14 fitur pra-pendaftaran + tabel pengecualian *leakage*, split `80/20`, pipeline `src/`, implementasi etika berbasis metrik di `src/ethics.py`. | [`METODOLOGI_DAN_HASIL.md`](METODOLOGI_DAN_HASIL.md) (Bab 1–2), [`RINGKASAN_PROYEK.md`](RINGKASAN_PROYEK.md) (Bab 5) |
| **IV. Hasil Eksperimen & Evaluasi** | ~2,5–3,0 hlm | Tabel 1–7 hasil aktual (distribusi, bobot $W(a,y)$, metrik Baseline vs. Reweighed, *Confusion Matrix*, subkelompok Gender, audit sekunder Displaced & Age Group, uji diagnostik), plus *screenshot* 5 tab AdilAI. | [`METODOLOGI_DAN_HASIL.md`](METODOLOGI_DAN_HASIL.md) (Bab 3) |
| **V. Pembahasan & Refleksi Etis** | ~1,5–2,0 hlm | Pembahasan *trade-off* akurasi vs. paritas, efek *leveling down*, alasan menunda `ExponentiatedGradient`, batasan kausal/timing fitur, penegasan non-sertifikasi syariah. | [`METODOLOGI_DAN_HASIL.md`](METODOLOGI_DAN_HASIL.md) (Bab 4–5), [`LANDASAN_ETIKA_ISLAM.md`](LANDASAN_ETIKA_ISLAM.md) |
| **VI. Kesimpulan & Pekerjaan Lanjutan** | ~0,5 hlm | Simpulan jujur atas temuan aktual & rekomendasi pengembangan lanjutan di luar purwarupa ini. | [`METODOLOGI_DAN_HASIL.md`](METODOLOGI_DAN_HASIL.md) |
| **References & Lampiran Transparansi AI** | ~0,5–1,0 hlm | Daftar pustaka format IEEE yang telah diverifikasi + Pernyataan Kontribusi & Transparansi AI (Bab 7.2). | [`REFERENSI.md`](REFERENSI.md) & `README.md` (Bab 6) |

---

## 4. Informasi yang Masih Harus Dilengkapi oleh Anggota Kelompok

Agar dokumen proposal dan laporan IEEE siap dikumpulkan, anggota kelompok wajib melengkapi data berikut (yang saat ini belum tersedia / `TBD`):

1. **Identitas Kelompok & Mata Kuliah:** Nama lengkap, NIM, kelas/semester, nama dosen pengampu, dan tanggal pengumpulan resmi Milestone 1, 2, dan 3 (`TBD`).
2. **Tautan Repositori Publik/Kampus:** URL GitHub/GitLab resmi kelompok setelah kode siap dan diizinkan untuk dipublikasikan (`TBD`).
3. **Tangkapan Layar (*Screenshot*) Dasbor Lokal:** Jalankan `streamlit run app.py` secara lokal dan ambil *screenshot* beresolusi baik untuk Tab 1–5 (beserta grafik Plotly-nya) guna disisipkan pada Bab IV makalah IEEE.
4. **Verifikasi Dalil & Terjemahan Bahasa Indonesia:** Anggota 2 melengkapi teks Arab, terjemahan Kemenag RI, serta rincian edisi/halaman kitab fikih (lihat [`LANDASAN_ETIKA_ISLAM.md`](LANDASAN_ETIKA_ISLAM.md) Bab 2 dan [`REFERENSI.md`](REFERENSI.md)).
5. **Pengisian Lembar Transparansi AI:** Seluruh 3 anggota meninjau, mengisi kontribusi aktual masing-masing, dan menandatangani pernyataan transparansi AI (Bab 7.2).
