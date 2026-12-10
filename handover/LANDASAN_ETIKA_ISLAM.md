# Landasan Etika Islam dalam AdilAI

Dokumen ini menjelaskan bagaimana prinsip-prinsip etika Islam yang dipersyaratkan pada **Topik B** diintegrasikan secara nyata ke dalam kode (`src/ethics.py`) dan antarmuka AdilAI, sekaligus menandai bagian rujukan yang masih memerlukan verifikasi manual oleh anggota kelompok (khususnya Anggota 2).

> **Penegasan Penting (Bukan Sertifikasi Syariah):**  
> AdilAI **tidak** menghitung skor kepatuhan syariah dan **tidak** memberikan sertifikasi halal/syariah terhadap suatu model AI. Ambang peringatan di dalam kode (`Recall < 0.50`, `FNR > 0.50`, `Balanced Accuracy < 0.65`, `DPD/EOD > 0.10`) bersifat **ambang heuristik demonstrasi**, bukan hukum syariah.

---

## 1. Pemetaan Prinsip Etika Islam ke Fungsionalitas & Temuan Aktual

### 1.1 *Al-'Adl* (Keadilan Komparatif dan Objektivitas)
- **Makna Prinsip:** Menegakkan keadilan tanpa memihak dan menjauhi kezaliman dalam penilaian.
- **Implementasi di AdilAI:** Dioperasionalkan lewat audit perbandingan disparitas antar-kelompok menggunakan metrik **Demographic Parity Difference (DPD)** dan **Equalized Odds Difference (EOD)** pada model Baseline vs. Reweighing (`src/fairness.py` & `src/ethics.py`).
- **Kaitan dengan Temuan Aktual:** Baseline menunjukkan `DPD = 0,1202` dan `EOD = 0,1857`; setelah Reweighing turun menjadi `DPD = 0,0805` dan `EOD = 0,1182`. Namun sistem memperingatkan secara eksplisit bahwa nilai DPD/EOD yang masih di atas `0,10` (ambang heuristik) maupun nilai yang mengecil **belum** otomatis membuktikan keadilan substantif.
- **Rujukan Dasar:** QS. An-Nahl (16:90), QS. An-Nisa (4:135), QS. Al-Ma'idah (5:8).

### 1.2 *Al-Musawah* (Kesetaraan Martabat Manusia)
- **Makna Prinsip:** Seluruh manusia setara martabatnya; penilaian tidak boleh didasarkan pada perlakuan diskriminatif atas sifat lahiriah.
- **Implementasi di AdilAI:**
  1. `Gender` dikeluarkan dari fitur input model utama (`src/data_loader.py`), tetapi tetap disimpan untuk mengaudit kesetaraan hasil per subkelompok.
  2. Tab 4 dan `src/ethics.py` memaksa transparansi kinerja per subkelompok (*Selection Rate*, *TPR*, *FPR*, *FNR*) dan memiliki **detektor otomatis efek *leveling down***.
  3. Untuk audit sekunder (`Displaced` dan `Age Group`), sistem menampilkan peringatan bahwa mitigasi hanya dioptimalkan untuk `Gender`.
- **Kaitan dengan Temuan Aktual:** Meski `Gender` tidak masuk fitur input, disparitas tetap muncul (`Perempuan TPR = 0,2809` vs. `Laki-laki TPR = 0,0952`). Selain itu, Reweighing memicu *leveling down* (TPR Perempuan turun menjadi `0,2135`, sementara TPR Laki-laki tetap `0,0952`).
- **Rujukan Dasar:** QS. Al-Hujurat (49:13); HR. Muslim no. 2564c.

### 1.3 *Hifz al-Mal* (Penjagaan dan Sirkulasi Harta / Dukungan Pendidikan)
- **Makna Prinsip:** Salah satu dari lima tujuan pokok syariah (*Al-Daruriyyat al-Khams* dalam *Maqashid Syariah*), yang menekankan agar sumber daya finansial tidak beredar secara timpang dan dikelola untuk kemaslahatan.
- **Implementasi di AdilAI:** `src/ethics.py` memantau perubahan jumlah **False Negative (FN)** terukur sebelum dan sesudah mitigasi sebagai bahan refleksi atas akses dukungan finansial pendidikan.
- **Kaitan dengan Temuan Aktual:** Pada data uji (`n = 885`, dengan `220` penerima historis), jumlah FN terukur meningkat dari `166` (Baseline) menjadi `178` (Reweighed). Modul etika menyoroti hal ini sebagai catatan kritis—serta menegaskan bahwa label `Scholarship holder` tetap merupakan status historis, bukan kelayakan objektif yang terverifikasi.
- **Rujukan Dasar:** QS. Al-Hashr (59:7); Kerangka *Maqashid Syariah* klasik (*Al-Mustasfa* oleh Al-Ghazali; *Al-Muwafaqat* oleh Al-Shatibi).

### 1.4 Pencegahan Bahaya (*La Dharar wa la Dhirar* & *Dar' al-Mafasid*)
- **Makna Prinsip:** Larangan menimbulkan mudarat serta kaidah fikih bahwa menolak kerusakan (*dar' al-mafasid*) didahulukan atas meraih manfaat (*jalb al-mashalih*).
- **Implementasi di AdilAI:** Ketika `Recall < 0,50`, `Balanced Accuracy < 0,65`, `FNR > 0,50`, atau `Recall` turun setelah mitigasi, `src/ethics.py` memicu peringatan bahaya (*warning*) bahwa model berisiko menimbulkan penolakan keliru apabila dipakai sebagai pengambil keputusan otomatis.
- **Kaitan dengan Temuan Aktual:** Karena *Recall* hanya `0,2455` (Baseline) dan turun menjadi `0,1909` (Reweighed), serta *FNR* Laki-laki mencapai `0,9048` dan Perempuan `0,7191–0,7865`, aplikasi selalu menekankan bahwa model hanya layak sebagai **alat audit edukatif**.
- **Rujukan Dasar:** Hadis ke-32 *Al-Arba'in an-Nawawiyyah* (*"La darar wa la dirar"*); Kaidah Fikih *Al-dhararu yuzal* (*Majallat al-Ahkam al-'Adliyyah* Pasal 20) dan *Dar' al-mafasid muqaddam 'ala jalb al-mashalih*.

### 1.5 *Amanah* & *Al-Shidq* (Tanggung Jawab Data & Kejujuran Ilmiah)
- **Makna Prinsip:** Menunaikan amanah secara adil dan menjaga kejujuran ilmiah (juga ditegaskan dalam Panduan Tugas Besar Bab 7.1).
- **Implementasi di AdilAI:**
  - Tidak menyembunyikan metrik yang buruk (mengakui *recall* rendah dan efek *leveling down*).
  - Tidak mengganti metrik tak terdefinisi dengan `0,0` secara diam-diam (menampilkan `Tidak terdefinisi`).
  - Memisahkan secara jelas keterbatasan dataset dan ketiadaan bukti kausal atas dugaan fitur proksi maupun absennya data pendapatan.
- **Rujukan Dasar:** QS. An-Nisa (4:58); Panduan Tugas Besar Bab 7.1.

---

## 2. Daftar Rujukan yang Masih Memerlukan Verifikasi Manusia (Tugas Anggota 2)

Sebelum dimasukkan ke dalam proposal (Minggu ke-9) dan laporan ilmiah IEEE (Minggu ke-15), Anggota 2 (`TBD`) wajib memverifikasi secara langsung hal-hal berikut:

1. **Teks Arab & Terjemahan Resmi Bahasa Indonesia (Kemenag RI):**
   - Di dalam kode dan laporan Fase 1–3, rujukan ayat Al-Qur'an diperiksa melalui Quran.com (terjemah Inggris *Sahih International*). Untuk laporan berbahasa Indonesia, **periksa dan gunakan teks Arab serta terjemahan resmi Al-Qur'an Kementerian Agama RI** untuk QS. 16:90, 4:135, 5:8, 49:13, 59:7, dan 4:58.
2. **Teks Arab & Konteks Syarah Hadis:**
   - Verifikasi langsung teks Arab, matan, dan syarah **HR. Muslim no. 2564c** (`https://sunnah.com/muslim:2564c`) dan **Hadis ke-32 *Al-Arba'in an-Nawawiyyah*** (`https://sunnah.com/nawawi40:32`).
   - *Catatan kehati-hatian:* Hindari mengklaim derajat sanad tambahan dari kitab sekunder tanpa memeriksa langsung kitab *tahqiq* aslinya. Cukup cantumkan sumber utama yang terverifikasi (*Shahih Muslim* dan *Al-Arba'in an-Nawawiyyah*).
3. **Edisi Cetak & Halaman Kitab Klasik (*Usul al-Fiqh* & *Qawaid Fiqhiyyah*):**
   - Verifikasi edisi penerbit, jilid, dan nomor halaman untuk *Al-Mustasfa min 'Ilm al-Usul* (Imam Al-Ghazali), *Al-Muwafaqat fi Usul al-Shariah* (Imam Al-Shatibi), dan *Majallat al-Ahkam al-'Adliyyah* (Pasal 20) agar kutipan bibliografi IEEE lengkap dan akurat.
4. **Kesesuaian Istilah Syariah dengan Dosen Pengampu:**
   - Konfirmasikan saat bimbingan/Milestone 1 apakah dosen pengampu menghendaki tambahan rujukan fatwa atau literatur Indonesia spesifik untuk Topik B.
