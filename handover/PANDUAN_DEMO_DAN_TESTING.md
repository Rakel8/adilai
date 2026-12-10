# Panduan Demonstrasi, Pengujian Pengguna, dan Tanya Jawab

Dokumen ini membantu anggota kelompok (terutama **Anggota 3** untuk dokumentasi, pengujian pengguna, serta penyuntingan video, dan **seluruh anggota** untuk penjelasan video & presentasi akhir) dalam menjalankan, menguji, dan mendemonstrasikan **AdilAI**.

> **Pemisahan Aturan:** Dokumen ini membedakan secara tegas antara **Ketentuan Resmi** (dari `Panduan_Tugas_Besar_ICT_dan_Islam.docx`) dan **Rekomendasi Tim** (saran teknis/presentasi yang fleksibel).

---

## 1. Instalasi & Menjalankan Aplikasi Secara Lokal

*(Bagian ini mengikuti konfigurasi terverifikasi AdilAI pada `Python 3.13`.)*

### Prasyarat
- Python `3.13` (teruji pada Windows dengan `Python 3.13.0`).
- Berkas dataset [`data/raw/uci_697.csv`](https://archive.ics.uci.edu/static/public/697/data.csv) tersedia di direktori `data/raw/`. Jika belum ada, unduh langsung dari `https://archive.ics.uci.edu/static/public/697/data.csv` (495.642 byte, 4.424 baris × 37 kolom, `SHA-256: a1b1a6531bbb93a5c7fdf0093b47172776652a4ffb12342fb79655c85b74801b`).

### Langkah Menjalankan (PowerShell)
```powershell
# 1. Buat & aktifkan virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Pasang dependensi terverifikasi
pip install -r requirements.txt

# 3. Jalankan tes otomatis (opsional untuk verifikasi cepat)
pytest -v

# 4. Jalankan dasbor Streamlit AdilAI
streamlit run app.py
```
Buka alamat lokal yang muncul di terminal (bawaan: `http://localhost:8501`).

---

## 2. Penjelasan Singkat Tiap Tab Dasbor

| Tab | Apa yang Ditampilkan | Poin Penting Saat Demo |
| :--- | :--- | :--- |
| **1. Ringkasan** | Peringatan edukatif di atas halaman, 4 kartu metrik (`Accuracy`, `Balanced Accuracy`, `DPD`, `EOD`), temuan utama, dan catatan *leveling down*. | Tunjukkan bahwa `Scholarship holder` adalah **status historis**, bukan kelayakan objektif, dan disparitas tetap ada tanpa `Gender` di input. |
| **2. Eksplorasi Dataset** | Info UCI #697 (`CC BY 4.0`), metrik jumlah baris/kolom, pemilih distribusi subkelompok (`Gender`, `Displaced`, `Age Group`), daftar 14 fitur input, & tabel kolom terkecuali. | Tekankan pembuangan fitur pasca-semester agar tidak terjadi *data leakage*, sambil mengakui ketidakpastian *timing* fitur pendaftaran. |
| **3. Evaluasi Model** | Metrik uji Baseline Logistic Regression (`n=885`), *Confusion Matrix* interaktif, peringatan *Recall* rendah (`0,2455`), & grafik 12 koefisien teratas. | Jelaskan mengapa model ini **tidak layak** dipakai sebagai penentu otomatis (`166` dari `220` penerima historis terlewat). |
| **4. Audit dan Mitigasi Bias** | Pilihan atribut (`Gender` utama; `Displaced` & `Age Group` sekunder), perbandingan kinerja vs. DPD/EOD, grafik & tabel subkelompok, peringatan *leveling down*, & bobot Reweighing $W(a,y)$. | Saat memilih `Displaced`/`Age Group`, tunjukkan banner bahwa mitigasi dioptimalkan untuk `Gender`. Soroti bahwa penurunan `DPD/EOD` terjadi lewat *leveling down* (TPR Perempuan turun, TPR Laki-laki tetap). |
| **5. Etika Islam dan Batasan Metodologis** | Penegasan non-sertifikasi, observasi & peringatan etis yang dihitung langsung dari metrik aktual, tabel rujukan Islam terverifikasi, 5 batasan metodologis, & tombol unduh Markdown. | Tegaskan bahwa ambang di kode adalah **ambang heuristik demonstrasi**, bukan fatwa/sertifikasi syariah. |

---

## 3. *Checklist* Pengujian dari Sisi Pengguna (*User-Facing Testing* — Anggota 3)

Centang setiap butir sebelum merekam video demo atau melakukan presentasi:

- [ ] **Startup Bersih:** `streamlit run app.py` berjalan tanpa pesan *traceback* atau error merah.
- [ ] **Banner Peringatan Terbaca:** Peringatan edukatif di bagian atas halaman jelas terlihat dan tidak terpotong.
- [ ] **Tab 1 (*Ringkasan*):** 4 metrik KPI dan delta tampil; judul *"Disparitas Tetap Ada Tanpa Gender sebagai Fitur Input"* dan catatan *leveling down* terbaca jelas.
- [ ] **Tab 2 (*Eksplorasi Dataset*):** Dropdown (`Gender`, `Displaced`, `Age Group`) mengubah grafik dan tabel dengan mulus; tabel kolom yang dikecualikan terbungkus rapi.
- [ ] **Tab 3 (*Evaluasi Model*):** *Confusion Matrix* (`TN=617, FP=48, FN=166, TP=54`) dan grafik koefisien muncul lengkap; label tidak saling bertumpuk.
- [ ] **Tab 4 (*Audit dan Mitigasi Bias*):**
  - [ ] Mode `Gender`: menampilkan `DPD 0.1202 -> 0.0805` dan `EOD 0.1857 -> 0.1182`, plus kotak peringatan *leveling down*.
  - [ ] Mode `Displaced` dan `Age Group`: muncul kotak info biru bahwa mitigasi dioptimalkan untuk `Gender`.
  - [ ] Expander bobot Reweighing $W(a,y)$ dapat dibuka dan menampilkan 4 sel data latih.
- [ ] **Tab 5 (*Etika Islam*):** Mengubah dropdown atribut memperbarui observasi etika dinamis; tabel rujukan dapat dibaca penuh; tombol *Unduh Ringkasan Audit (Markdown)* mengunduh berkas `.md` yang valid.
- [ ] **Uji Penanganan Error (opsional):** Memastikan pesan error bahasa Indonesia yang rapi muncul jika berkas CSV dipindah sementara (lalu kembalikan berkas CSV).

---

## 4. Struktur Video Demonstrasi (`7–10 Menit`, Minimal `1080p`)

### Ketentuan Resmi (Bab 5.3 Panduan)
- **Durasi Wajib:** `7–10 menit`.
- **Resolusi Minimum:** `1080p`.
- **Isi Wajib:** Latar belakang masalah, cara kerja sistem, hasil pengujian, dan penutup.

### Rekomendasi Tim: Alur Video & Pembagian Bicara (3 Anggota, Nama `TBD`)

*(Anggota 3 bertanggung jawab menyunting video akhir; seluruh anggota menjelaskan secara lisan sesuai bagian masing-masing.)*

| Segmen | Estimasi Durasi | Pembicara yang Disarankan | Materi yang Disampaikan |
| :--- | :---: | :--- | :--- |
| **1. Pembukaan & Latar Belakang** | ~1,5 mnt | **Anggota 2 (`TBD`)** | Pengenalan tim, Topik B, urgensi audit bias pada layanan akademik, klarifikasi `Scholarship holder` sebagai status historis, & prinsip *Al-'Adl* / *Al-Musawah*. |
| **2. Arsitektur, Dataset & Metodologi** | ~2,0 mnt | **Anggota 1 (`TBD`)** | Penjelasan UCI #697, seleksi 14 fitur pra-pendaftaran (anti-kebocoran), split `80/20`, Logistic Regression, DPD, EOD, dan rumus Reweighing data latih. |
| **3. Demo Langsung Dasbor AdilAI (Tab 1–4)** | ~3,0 mnt | **Anggota 1 / Anggota 3 (`TBD`)** | Rekaman layar `http://localhost:8501`: telusuri Tab 1–3, lalu peragakan Tab 4 (`Gender` vs. `Displaced`/`Age Group`), tunjukkan penurunan DPD/EOD sekaligus *trade-off* & efek *leveling down*. |
| **4. Demo Tab 5, Etika Islam & Batasan** | ~1,5 mnt | **Anggota 2 (`TBD`)** | Tunjukkan Tab 5 (peringatan dinamis, non-sertifikasi syariah, *La Dharar wa la Dhirar*, *Hifz al-Mal*, *Amanah/Al-Shidq*), lalu akhiri dengan 5 batasan metodologis. |
| **5. Hasil Uji Teknis & Penutup** | ~1,0 mnt | **Anggota 3 (`TBD`)** | Ringkas hasil pengujian (`12 passed` di `pytest` & pengujian pengguna), simpulan jujur bahwa AdilAI adalah alat audit edukatif, & penutup. |

*(Total durasi target: `~9 menit` — nyaman di dalam rentang wajib `7–10 menit`.)*

---

## 5. Bank Pertanyaan Tanya Jawab (*Sidang / Gelar Karya*)

1. **Mengapa hanya memakai Logistic Regression, bukan Random Forest atau Deep Learning?**  
   *Jawaban:* Logistic Regression cepat, stabil, mendukung `sample_weight` secara langsung untuk Reweighing, dan koefisiennya dapat diperiksa. Sesuai evaluasi teknis Fase 2, keterbatasan utama ada pada ketiadaan fitur pendapatan di dataset, bukan kurangnya kompleksitas model.
2. **Apakah nilai DPD `0,0805` dan EOD `0,1182` berarti model sekarang sudah adil dan sesuai syariah?**  
   *Jawaban:* **Tidak.** Nilai DPD/EOD yang lebih kecil tidak berarti hasil lebih adil secara substantif. Pada uji AdilAI, penurunan disparitas justru terjadi lewat *leveling down* (TPR Perempuan turun dari `0,2809` ke `0,2135`, sementara TPR Laki-laki tetap `0,0952`). Selain itu, metrik statistik bukan sertifikasi syariah.
3. **Apakah hasil audit ini membuktikan kampus asal di Portugal melakukan diskriminasi gender?**  
   *Jawaban:* **Tidak.** Dataset UCI #697 tidak memuat pendapatan rumah tangga numerik, dan perbedaan historis `Scholarship holder` dapat dipengaruhi oleh kriteria ekonomi yang tidak terekam atau komposisi program studi. Audit ini hanya mengukur perilaku model pada data observasional, bukan membuktikan diskriminasi hukum.
4. **Mengapa fitur nilai semester 1 dan 2 serta kolom `Debtor` dibuang?**  
   *Jawaban:* Nilai semester 1–2 terjadi setelah pendaftaran, dan status `Debtor` / `Tuition fees up to date` dapat dipengaruhi oleh status beasiswa itu sendiri (*data leakage*). Memasukkannya akan menghasilkan akurasi semu yang tidak valid.
5. **Mengapa *Recall* model sangat rendah (`0,2455` $\rightarrow$ `0,1909`)?**  
   *Jawaban:* Kelas penerima historis hanya `24,84%` dan dataset tidak memuat fitur pendapatan rumah tangga yang krusial dalam seleksi beasiswa. Meski ketiadaan pendapatan adalah penjelasan yang masuk akal secara konseptual, hubungan kausalnya belum diuji secara empiris. Justru temuan *recall* rendah ini menjadi bukti penting di bawah prinsip *La Dharar wa la Dhirar* agar model **tidak** dipakai sebagai pengambil keputusan otomatis.
6. **Mengapa `ExponentiatedGradient` tidak dipakai?**  
   *Jawaban:* Pada validasi Fase 2, Reweighing sudah menunjukkan penurunan DPD (`-33,0%`) dan EOD (`-36,3%`) secara transparan tanpa menambah kompleksitas prediktor acak, sementara kendala utama berupa rendahnya *recall* tidak dapat diselesaikan oleh batasan paritas *in-processing*.
7. **Bagaimana prinsip Islam benar-benar masuk ke kode program (bukan hanya di laporan)?**  
   *Jawaban:* Di modul `src/ethics.py`, sistem mengevaluasi metrik aktual pasca-pelatihan (DPD, EOD, *Recall*, *Balanced Accuracy*, FNR subkelompok, FN *count*, dan deteksi *leveling down*) untuk menghasilkan observasi dan peringatan dinamis di Tab 5 yang terhubung ke *Al-'Adl*, *Al-Musawah*, *Hifz al-Mal*, *La Dharar wa la Dhirar*, dan *Amanah/Al-Shidq*, lengkap dengan penegasan bahwa ambang tersebut bersifat heuristik dan bukan sertifikasi syariah.
