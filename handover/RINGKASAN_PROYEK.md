# Ringkasan Proyek AdilAI

Dokumen ini menjelaskan latar belakang, tujuan, cara kerja aplikasi, dataset, serta konsep inti *machine learning* dan keadilan algoritmik pada proyek **AdilAI** dengan bahasa yang ringkas dan mudah dipahami.

---

## 1. Latar Belakang & Rumusan Masalah

Penggunaan algoritma *machine learning* untuk membantu seleksi layanan akademik maupun finansial semakin umum. Namun, model yang dilatih dari data historis institusi dapat mewarisi atau memperbesar ketimpangan distribusi antar-kelompok demografis, bahkan ketika atribut sensitif seperti `Gender` tidak dimasukkan secara langsung ke dalam input model.

Pada studi kasus **AdilAI** (Topik B: *Sistem Audit dan Mitigasi Bias Algoritma pada Layanan Finansial / Akademik*), kita mengaudit model klasifikasi yang dilatih mereproduksi pola status penerima beasiswa historis (`Scholarship holder`) pada dataset pendidikan tinggi **UCI #697**. Masalah utama yang diteliti adalah:
1. Sejauh mana model *baseline* (**Logistic Regression**) yang dilatih dari fitur pra-pendaftaran menunjukkan disparitas antar-kelompok `Gender` (serta bagaimana dampaknya pada kelompok `Displaced` dan `Age Group`)?
2. Apakah teknik mitigasi *pre-processing* (**Reweighing**) mampu mengurangi disparitas statistik tersebut, dan apa konsekuensinya (*trade-off*) terhadap akurasi, *recall*, serta kinerja tiap subkelompok?
3. Bagaimana temuan audit tersebut direfleksikan secara jujur dalam kerangka etika Islam (*Al-'Adl*, *Al-Musawah*, *Hifz al-Mal*, pencegahan bahaya, dan *Amanah / Al-Shidq*)?

> **Batasan Penting:** Label `Scholarship holder` pada UCI #697 mencerminkan **status historis** (apakah mahasiswa tercatat memegang beasiswa di institusi asal), **bukan** kelayakan kebutuhan atau prestasi yang terverifikasi secara objektif.

---

## 2. Tujuan Proyek

1. Membangun purwarupa dasbor web lokal **Streamlit** berbahasa Indonesia (**AdilAI**) untuk mengaudit dan memitigasi model Logistic Regression pada pola alokasi beasiswa historis.
2. Mengukur kinerja klasifikasi dan dua metrik keadilan wajib (**Demographic Parity Difference** dan **Equalized Odds Difference**) sebelum dan sesudah **Reweighing**.
3. Mengintegrasikan observasi dan peringatan etika Islam secara eksplisit di dalam kode program berdasarkan nilai metrik aktual—tanpa mengklaim sertifikasi syariah numerik.
4. Menyediakan bahan ilmiah yang jujur (*Al-Shidq*), termasuk melaporkan hasil yang kurang baik (*recall* rendah) serta efek *leveling down* secara apa adanya.

---

## 3. Fungsionalitas Aplikasi AdilAI (5 Tab Dasbor)

| Tab Dasbor | Fungsi untuk Pengguna |
| :--- | :--- |
| **1. Ringkasan** | Menampilkan peringatan penggunaan edukatif, ringkasan 4 metrik utama (*Accuracy*, *Balanced Accuracy*, *DPD*, *EOD*), temuan utama, serta catatan *leveling down*. |
| **2. Eksplorasi Dataset** | Menampilkan informasi sumber UCI #697 (`CC BY 4.0`), ukuran dataset (`4.424` baris, `37` kolom), distribusi historis berdasarkan `Gender`, `Displaced`, dan `Age Group`, serta daftar 14 fitur pra-pendaftaran vs. kolom yang dikecualikan. |
| **3. Evaluasi Model** | Menampilkan metrik uji model Baseline Logistic Regression (`n = 885`), *Confusion Matrix*, peringatan *recall* rendah, dan 12 koefisien fitur terbesar (sebagai asosiasi linear, bukan sebab-akibat). |
| **4. Audit dan Mitigasi Bias** | Memungkinkan pengguna memilih atribut audit (`Gender` sebagai utama; `Displaced` dan `Age Group` sebagai audit sekunder *read-only*), membandingkan Baseline vs. Reweighing secara berdampingan, melihat rincian tiap subkelompok, serta memeriksa bobot latih $W(a, y)$. |
| **5. Etika Islam dan Batasan Metodologis** | Menampilkan peringatan etika dinamis yang dihitung dari metrik aktual (dengan ambang heuristik demonstrasi), tabel rujukan ayat/hadis/kaidah fikih terverifikasi, 5 batasan metodologis utama, serta tombol unduh ringkasan audit berformat Markdown. |

**Yang sengaja tidak dimasukkan ke AdilAI** (agar purwarupa fokus, stabil, dan bebas kerumitan berlebih): model selain Logistic Regression, *ExponentiatedGradient* (ditunda/deferred), simulator data sintetis, prediksi kelayakan individu, sistem login/RBAC, basis data eksternal, API eksternal, maupun *deployment* cloud.

---

## 4. Ringkasan Dataset (UCI #697)

- **Nama:** *Predict Students' Dropout and Academic Success* (Realinho et al., 2022, Politeknik Portalegre, Portugal; Lisensi `CC BY 4.0`).
- **Ukuran:** `4.424` mahasiswa, `37` kolom (`0` nilai kosong, `0` baris duplikat).
- **Target (`Scholarship holder`):** `1.099` (`24,84%`) penerima historis (`1`) dan `3.325` (`75,16%`) non-penerima (`0`).
- **Atribut Sensitif:**
  - **Utama:** `Gender` — `Perempuan (0)`: `2.868` (`30,23%` penerima historis); `Laki-laki (1)`: `1.556` (`14,91%` penerima historis).
  - **Sekunder (opsional *read-only*):** `Displaced` (`1.998` vs. `2.426`) dan `Age Group` (`<=20`: `2.551` vs. `>20`: `1.873`).

---

## 5. Alur Kerja & Arsitektur Sistem Sederhana

```text
[data/raw/uci_697.csv (4.424 baris)]
               │
               ▼
[src/data_loader.py] ──► Pilih 14 fitur pra-pendaftaran (tanpa Gender & tanpa fitur semester 1-2)
               │         Bagi data tetap 80% latih (3.539) / 20% uji (885), terstratifikasi
               │
      ┌────────┴────────┐
      ▼                 ▼
[Baseline LogReg]   [src/mitigation.py: Hitung bobot Reweighing W(a,y) dari data latih saja]
      │                 │
      │                 ▼
      │             [Reweighed LogReg (dilatih dengan sample_weight)]
      └────────┬────────┘
               ▼
[src/fairness.py] ──► Evaluasi di test set yang sama (Accuracy, BalAcc, DPD, EOD, TPR/FPR/FNR)
               │
               ▼
[src/ethics.py]   ──► Hasilkan observasi & peringatan etika Islam berbasis metrik aktual
               │
               ▼
[app.py (Streamlit 5 Tab)] ──► Visualisasi interaktif & unduhan laporan ringkas Markdown
```

---

## 6. Penjelasan Konsep Teknis dengan Bahasa Sederhana

1. **Logistic Regression:**
   Model klasifikasi linear klasik yang menghitung peluang biner ($0$ atau $1$) dari kombinasi berbobot fitur-fitur input. Dipilih karena cepat, stabil, mendukung pembobotan sampel (`sample_weight`), dan bobot fiturnya mudah diperiksa (transparan).

2. **Demographic Parity Difference (DPD):**
   Mengukur selisih **tingkat prediksi positif (*Selection Rate*)** antar-kelompok sensitif (misalnya proporsi perempuan yang diprediksi menerima beasiswa dikurangi proporsi laki-laki yang diprediksi menerima beasiswa):
   $$\text{DPD} = \left| P(\hat{Y}=1 \mid A=\text{Perempuan}) - P(\hat{Y}=1 \mid A=\text{Laki-laki}) \right|$$
   Nilai `0` berarti laju prediksi positif sama persis antar-kelompok. **Catatan:** DPD tidak memeriksa apakah prediksi tersebut benar atau salah terhadap label aktual $Y$.

3. **Equalized Odds Difference (EOD):**
   Mengukur selisih terbesar antara kesenjangan **True Positive Rate (TPR / *Recall*)** dan kesenjangan **False Positive Rate (FPR)** antar-kelompok:
   $$\text{EOD} = \max\left( |\text{TPR}_A - \text{TPR}_B|, \; |\text{FPR}_A - \text{FPR}_B| \right)$$
   Nilai `0` berarti peluang kandidat positif historis terdeteksi (TPR) maupun kekeliruan positif (FPR) setara antar-kelompok.

4. **Reweighing (Kamiran & Calders, 2012):**
   Metode *pre-processing* yang memberi bobot berbeda pada setiap baris **data latih** tanpa mengubah nilai fitur maupun label aslinya. Untuk kombinasi kelompok sensitif $A=a$ dan label $Y=y$, bobot dihitung dari data latih saja:
   $$W(a, y) = \frac{P_{\text{latih}}(A = a) \times P_{\text{latih}}(Y = y)}{P_{\text{latih}}(A = a \land Y = y)}$$
   Kelompok-label yang jarang terjadi secara historis (mis. laki-laki penerima beasiswa) diberi bobot `> 1`, sedangkan yang terlalu dominan diberi bobot `< 1`, lalu bobot dimasukkan ke Logistic Regression lewat `sample_weight`.
