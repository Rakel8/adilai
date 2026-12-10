# Daftar Referensi Konsolidasi AdilAI

Semua rujukan di bawah ini telah diperiksa dari sumber yang digunakan selama Fase 1–4. Rujukan yang detail edisi cetak, DOI, atau terjemahan resminya belum diverifikasi ditandai secara eksplisit pada kolom **Status Verifikasi** agar dilengkapi oleh anggota kelompok sebelum pengumpulan laporan IEEE.

---

## 1. Dokumen Resmi Mata Kuliah

| Sumber | Lokasi / Keterangan | Status Verifikasi |
| :--- | :--- | :--- |
| *Panduan Tugas Besar Rekayasa Perangkat Lunak dan Etika Islam — Mata Kuliah: ICT dan Islam* (TA 2026/2027) | Tersedia sebagai [`Panduan_Tugas_Besar_ICT_dan_Islam.docx`](Panduan_Tugas_Besar_ICT_dan_Islam.docx) di dalam paket ini. | **Terverifikasi (Sumber Primer Lokal)** |

---

## 2. Dataset, Metodologi ML, dan Perangkat Lunak

| Kategori | Rujukan & Tautan | Status Verifikasi |
| :--- | :--- | :--- |
| **Dataset Utama (UCI #697)** | Realinho, V., Machado, J., Baptista, L., & Martins, M. V. (2022). *Predict Students' Dropout and Academic Success*. UCI Machine Learning Repository (Lisensi `CC BY 4.0`). Halaman: https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success \| CSV Langsung: https://archive.ics.uci.edu/static/public/697/data.csv | **Terverifikasi** (jumlah baris `4.424`, `37` kolom, & `SHA-256` terverifikasi lokal; *cek DOI artikel jurnal Data 2022 sebelum sitasi IEEE*). |
| **Pre-processing Reweighing** | Kamiran, F., & Calders, T. (2012). *Data preprocessing techniques for classification without discrimination*. Knowledge and Information Systems, 33(1), 1–33. | **Perlu Cek DOI/URL Penerbit** (rumus dan penulis/tahun terverifikasi; verifikasi DOI Springer jika diperlukan gaya sitasi IEEE). |
| **In-processing Reductions (Pembanding/Ditunda)** | Agarwal, A., Beygelzimer, A., Dudík, M., Langford, J., & Wallach, H. (2018). *A Reductions Approach to Fair Classification*. ICML 2018 (PMLR 80:60–69). https://proceedings.mlr.press/v80/agarwal18a.html | **Terverifikasi** |
| **Fairlearn** | Fairlearn Project (v0.15.0). Dokumentasi: https://fairlearn.org/ \| PyPI: https://pypi.org/project/fairlearn/ | **Terverifikasi** (`v0.15.0` teruji di Python `3.13.0`). |
| **Scikit-learn** | Pedregosa et al. / Scikit-learn (`1.10.0`). https://scikit-learn.org/ | **Terverifikasi** (sitasi makalah JMLR 2011 jika mengutip di IEEE). |
| **Streamlit & Plotly** | Streamlit (`1.68.0`): https://streamlit.io/ \| Plotly (`7.2.0`): https://plotly.com/python/ | **Terverifikasi** |
| **Templat Resmi IEEE** | IEEE Author Center — *Manuscript Templates for Conference Proceedings*: https://www.ieee.org/conferences/publishing/templates.html \| IEEE Template Selector: https://template-selector.ieee.org/ | **Terverifikasi** |

---

## 3. Rujukan Primer Al-Qur'an dan Hadis

| Prinsip | Sumber Primer & Tautan | Status Verifikasi & Tugas Cek Lanjutan |
| :--- | :--- | :--- |
| **Al-'Adl** | **QS. An-Nahl (16:90)** — https://quran.com/16/90<br>**QS. An-Nisa (4:135)** — https://quran.com/4/135<br>**QS. Al-Ma'idah (5:8)** — https://quran.com/5/8 | Terverifikasi di Quran.com (terjemah Inggris *Sahih International*). **Perlu verifikasi teks Arab & terjemahan resmi Kemenag RI** untuk laporan berbahasa Indonesia. |
| **Al-Musawah** | **QS. Al-Hujurat (49:13)** — https://quran.com/49/13<br>**HR. Muslim no. 2564c** — https://sunnah.com/muslim:2564c | Terverifikasi di Quran.com & Sunnah.com (*Sahih Muslim* 2564c). **Perlu cek teks Arab & terjemahan Kemenag RI / Indonesia** oleh Anggota 2. |
| **Hifz al-Mal** | **QS. Al-Hashr (59:7)** — https://quran.com/59/7 | Terverifikasi di Quran.com. **Perlu verifikasi teks Arab & terjemahan resmi Kemenag RI**. |
| **La Dharar wa la Dhirar** | **Hadis ke-32 *Al-Arba'in an-Nawawiyyah*** — https://sunnah.com/nawawi40:32 | Terverifikasi di Sunnah.com (Imam An-Nawawi mencantumkan *"hadis hasan"* dengan jalur penguat). **Cek matan Arab & syarah lengkapnya secara langsung**; hindari klaim derajat sanad tambahan dari luar tanpa verifikasi kitab *tahqiq* aslinya. |
| **Amanah** | **QS. An-Nisa (4:58)** — https://quran.com/4/58 | Terverifikasi di Quran.com. **Perlu verifikasi teks Arab & terjemahan resmi Kemenag RI**. |

---

## 4. Rujukan Klasik *Maqashid Syariah* dan *Qawaid Fiqhiyyah*

| Konsep | Karya & Tokoh | Status Verifikasi & Tugas Cek Lanjutan |
| :--- | :--- | :--- |
| **Maqashid Syariah (*Al-Daruriyyat al-Khams* & *Hifz al-Mal*)** | Imam Abu Hamid Al-Ghazali, *Al-Mustasfa min 'Ilm al-Usul*.<br>Imam Abu Ishaq Al-Shatibi, *Al-Muwafaqat fi Usul al-Shariah*. | **Belum lengkap detail bibliografi cetak:** Penamaan karya dan konsep *daruriyyat* terverifikasi secara konseptual, namun **edisi penerbit, tahun cetak, jilid, dan nomor halaman spesifik belum diverifikasi**. Wajib dilengkapi Anggota 2 jika dikutip langsung di makalah IEEE. |
| **Kaidah Fikih Pencegahan Bahaya** | *Al-dhararu yuzal* (*Majallat al-Ahkam al-'Adliyyah*, Pasal 20).<br>*Dar' al-mafasid muqaddam 'ala jalb al-mashalih*. | **Perlu verifikasi teks Arab & sumber edisi rujukan** (terjemahan/edisi *Majallat* atau kitab *Al-Asybah wa an-Naza'ir* Imam As-Suyuthi / Ibn Nujaym bila dirujuk sebagai sumber kaidah). |
