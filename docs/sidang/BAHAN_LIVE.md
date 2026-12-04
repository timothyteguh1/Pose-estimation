# Bahan Sidang: Modul 3.3.3.2 sampai 3.3.3.5 (tahap live), bagian B1 sampai B5

Disusun 26 November 2026 dari kartu B1 sampai B5 dan seluruh diskusi sesudahnya (18 sampai 26 November). Isi berkas ini:

- **B1 sampai B5** = tahap live (aplikasi), yaitu Gambar 3.3 sampai 3.8 dan Tabel 3.5 sampai 3.7 di buku.
- **Lampiran** (paling bawah) = rumus, skrip jejak, uji pra-demo, dan daftar periksa demo.

Tahap offline (pelatihan, A1 sampai A8) ada di berkas terpisah: [BAHAN_SIDANG.md](BAHAN_SIDANG.md). Bila pertanyaan menyentuh keduanya, jawab tahap offline dulu lalu sebut "di aplikasi live caranya sama dan kodenya dibahas di berkas live".

Berkas ini bahan belajar pribadi dan **tidak mengubah buku**. Semua nomor halaman buku memakai **nomor cetak** (halaman PDF dikurangi 9) pada PDF final 13 November.

## Daftar isi

| Bagian | Isi | Kotak gambar | Buku |
|---|---|---|---|
| [B1](#b1-sisi-browser) | Sisi browser: kamera atau video → YOLO11n → crop → MediaPipe → 33 titik dikirim | Gambar 3.3 (sisi client) | 3.3.3.2 [buku hlm 36-38](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45), Tabel 3.5 [buku hlm 38-39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=47) |
| [B2](#b2-sisi-server-dari-titik-ke-kelas-postur) | Sisi server: titik → 11 sudut → buffer 15 frame → 363 fitur → normalisasi → Random Forest → kelas window | Gambar 3.3 (sisi server) | 3.3.3.2 [buku hlm 37-39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=46), Tabel 3.5 |
| [B3](#b3-repetisi-dan-mae) | Repetisi dan MAE | Gambar 3.4 | 3.3.3.3 [buku hlm 39-41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=48), Tabel 3.6, Persamaan 4 dan 12 |
| [B4](#b4-evaluasi-siklus-gerakan) | Evaluasi siklus gerakan, dan kenapa jumlah siklus berbeda dari repetisi | Gambar 3.5 | 3.3.3.4 [buku hlm 41-43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50), Tabel 3.7 |
| [B5](#b5-antarmuka-dan-hasil-ke-layar) | Antarmuka: hasil AI menjadi teks, suara, dan ringkasan | Gambar 3.6 sampai 3.8 | 3.3.3.5 [buku hlm 43-46](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52), D1 Tabel 4.11, E1 Tabel 4.12 |
| [Lampiran](#lampiran) | Rumus, skrip jejak, uji pra-demo, daftar periksa demo | | |

## Cara pakai

1. **Klik tautan biru** untuk melompat ke baris kode. Di pratinjau (Ctrl+Shift+V) cukup klik. Di teks mentah pakai Ctrl+klik. Tautan buku membuka PDF di halaman yang tepat.
2. Setiap bagian B punya urutan yang sama: **Peta buku → kode**, **Pertanyaan pembuka**, **Alur**, **Masuk dan keluar**, **Kode inti** (Tujuan, kode, Urutan baca), **Tabel parameter**, **Angka nyata**, **Tanya-jawab**, **Peta cakupan**, **Catatan istilah**. B3 dan B4 punya tambahan **Jejak "bahasa kode"** dari diskusi. B4 punya bagian **Teori siklus lawan repetisi**.
3. **Jawaban lisan** sengaja pendek: satu kalimat paling banyak satu koma (koma desimal tidak dihitung). Bacakan apa adanya atau ringkas lagi dengan kata sendiri.
4. Bila tautan tidak melompat, **cuplikan kode** di bagian yang sama adalah cadangannya. Per 26 November sudah dicek otomatis: semua tautan kode (berkas dan baris), semua cuplikan kode terhadap sumbernya, semua kutipan buku di tabel "Peta buku → kode" dan kolom "Bukti buku" terhadap PDF final, semua tautan halaman buku, dan jumlah koma pada jawaban lisan. Pemeriksanya ada di `C:\Users\totit\Downloads\skripsi-alat-sidang\blive\cek_bahan.py`.
5. Nomor baris bergeser bila kode diedit. Setelah ini **jangan mengedit berkas kode** sebelum sidang, kecuali memang disengaja.

## Penanda yang dipakai

| Penanda | Arti | Cara menjawab |
|---|---|---|
| **buku hlm N** | Ada di buku pada halaman cetak N. Klik untuk membuka PDF. | Sebut subbab dan halamannya. |
| **tidak ada di buku** | Buku tidak memuat alasannya. Yang ada hanya nilai atau kodenya. | Jawab sebagai **fakta kode**. Jangan mengarang alasan. |
| **hitungan tambahan** | Angka dihitung dari data atau kode oleh skrip tambahan. Bukan angka resmi buku. | Pakai hanya bila ditanya, dan sebut bahwa itu bukan pengujian di buku. |
| **resmi** | Angka yang tertulis di buku (Tabel 4.7 sampai 4.13 dan seterusnya). | Boleh dikutip langsung. |
| **belum dicoba** | Hal yang belum diuji. | Pakai rumus jawaban di bawah. |

**Rumus jawaban untuk hal yang belum dicoba:** "Itu saran yang baik untuk pengembangan lanjutan. Kami belum mencobanya. Pilihan sekarang karena (sebut alasan dari buku bila ada)." Jangan menjanjikan hasil.

## Aturan menjawab (disepakati selama pembahasan B)

1. Alasan hanya dari **buku** atau dari yang sudah kita bahas. Bila buku tidak memuat alasan, katakan **tidak ada di buku** lalu jawab sebagai fakta kode.
2. Jangan klaim **kuat**, **akurat**, **berbasis sudut**, **robust**, atau **terbukti**. Pakai **dasar**, **pilihan rancangan**, dan **menunjukkan dapat dipakai**. Hsu et al. dipakai sebagai dasar, bukan bukti.
3. Tahap live tidak punya uji sendiri selain E2 (orang baru), D1 (antarmuka), dan E1 (kuesioner). Angka "hitungan tambahan" di berkas ini bukan hasil uji dan tidak ditulis sebagai hasil.
4. **AI utama, bukan fullstack.** WebSocket, CDN, header COOP dan COEP, dan HTML atau JS dijawab singkat di blok pendukung ([B1](#blok-pendukung-bukan-inti-ai)).
5. **Demo adalah ilustrasi, bukan bukti.** Bukti kinerja ada di Bab IV (E2 dan seterusnya).
6. Penguji anggota 2 diganti dosen yang kritis membaca buku dan rujukan. Klaim harus sempit dan jujur. Bila ia mengutip rujukan (misalnya Hsu et al.), akui dan beri jawaban yang terbatas.
7. Waktu proses server dan pengaruh fitur model **tidak dibahas di berkas ini**. Pengaruh fitur ada di berkas pertanyaan sulit (C4). Jangan menyebut model "berbasis sudut".

## Butir yang masih menunggu konfirmasi Anda

| Butir | Di mana | Yang perlu dipastikan |
|---|---|---|
| Rekaman demo dengan PT (Senin 30 November) | [B5](#daftar-periksa-demo) dan [Lampiran](#lampiran) | Belum pasti. Putuskan paling lambat Jumat 27 November malam. Cadangan: rekam Selasa 1 atau Rabu 2 Desember, atau video PT dari data latih lewat mode unggah dengan keterangan "bagian data latih". |
| Alasan angka 8°, 0,5 detik, 3 window, dan 12/12/14° | [B4](#b4-evaluasi-siklus-gerakan) | Alasannya hanya ada di komentar kode versi pertama, bukan di buku. Pastikan Anda setuju memakainya sebagai "alasan kami" sambil menyebut itu bukan dari buku. |
| Penyebab 12 dari 20 siklus kosong pada Gambar 3.8 | [B5](#b5-antarmuka-dan-hasil-ke-layar) | Videonya diketahui: tester 1, squat campuran backbend dan kneeinward, hasil gabungan klip dengan InShot. Penyebab pastinya belum ditelusuri. |
| Teks "Info teknis" di halaman aplikasi | [Daftar periksa demo](#daftar-periksa-demo) | Pada uji 18 November tulisannya masih "PASTI, bukan dugaan". Jangan membuka panel itu saat merekam, atau ganti teksnya. |
| Kalimat peringatan belum dibaca PT | [B5](#b5-antarmuka-dan-hasil-ke-layar) | Sudah dijawab: PT belum membaca enam kalimat. Jenis kesalahan (kelas) dari diskusi dengan PT. Jawaban lisan final ada di B5.3. |

## Istilah dasar (dipakai di semua bagian B)

| Istilah | Arti sederhana |
|---|---|
| Sisi client, sisi server | Client = browser di HP atau laptop yang membaca kamera dan menjalankan YOLO dan MediaPipe. Server = program Python yang menerima titik tubuh dan menghitung kelas, repetisi, dan siklus. |
| Pesan | Satu kiriman dari browser ke server berisi 33 titik tubuh satu frame. Paling banyak 30 pesan per detik. |
| Buffer | Antrean 15 frame terakhir di server. Frame baru mendorong yang tertua keluar. |
| Window | 15 frame berurutan (0,5 detik pada 30 frame per detik) yang diubah menjadi satu baris 363 fitur. Satu window = satu sampel untuk model. |
| Stride 1 | Window digeser satu frame tiap kali, jadi setiap pesan sesudah pesan ke-15 menghasilkan window baru. |
| Kelas | Satu dari 6 label per latihan (3 postur × 2 fase), misalnya `squat_correct_eccentric`. |
| Keyakinan | Nilai tertinggi dari `predict_proba` (porsi suara 100 pohon untuk kelas terpilih). Ambang penolakan tidak dipakai. |
| Sudut utama | Satu sudut per latihan untuk repetisi dan siklus: lutut (squat), siku (bench press), pinggul (deadlift). |
| Puncak, lembah (titik balik) | Sudut tertinggi dalam satu gerak naik, dan terendah dalam satu gerak turun. |
| Prominence | Seberapa jauh sudut harus bergeser dari titik ekstrem sebelum titik balik dianggap sah: 12, 12, dan 14 derajat. |
| Repetisi | Satu gerakan penuh turun dan naik yang terbukti selesai, dihitung oleh modul repetisi (B3). |
| Siklus | Potongan gerak dari satu penutupan sampai penutupan berikutnya, dinilai oleh modul evaluasi siklus (B4). Memuat fase turun dan naik sekaligus. |
| Banner | Kotak hasil di bawah video di layar (merah, hijau, atau netral). Istilah ini muncul di Tabel 4.11, bukan di 3.3.3.5. |
| Sesi | Satu kali pemakaian dari tombol Mulai sampai Stop atau video habis. Ringkasan hanya ada selama sesi. |

## Peta alur live: dari kamera sampai layar (contoh nyata)

Contoh satu video: `squat_correct_p1_left45_take01` (peserta 1, kamera diagonal kiri). Titik tubuh diambil dari berkas CSV hasil MediaPipe Python karena kiriman browser asli tidak tersimpan. Angka ini hitungan tambahan memakai kode resmi.

| Tahap | Keluaran | Angka pada contoh |
|---|---|---|
| [B1](#b1-sisi-browser) | 33 titik tubuh `[x, y, z, visibility]` per pesan | frame 1080 x 1920 diperkecil ke 405 x 720; YOLO 1 kotak skor 0,873; pesan 2.669 byte |
| [B2](#b2-sisi-server-dari-titik-ke-kelas-postur) | 11 sudut → buffer 15 → 363 fitur → normalisasi sudut → kelas window | frame 99: lutut kiri 61,2 derajat; kelas pertama muncul di pesan ke-15; sudut lutut 91,0 menjadi 0,368; `squat_correct_eccentric` dengan keyakinan 0,974 |
| [B3](#b3-repetisi-dan-mae) | jumlah repetisi dari satu sudut utama | video 467 frame: repetisi 4 (label 5 konsentrik, jadi kurang satu) |
| [B4](#b4-evaluasi-siklus-gerakan) | satu kelas atau kosong per siklus | 6 siklus ditutup: 1 kosong (potongan pembuka) dan 5 hasil `squat_correct_eccentric` |
| [B5](#b5-antarmuka-dan-hasil-ke-layar) | banner, suara, ringkasan | Repetisi 4; Siklus dinilai 6; "5 dari 5 siklus benar"; "1 siklus lain datanya kurang" |

## Menjalankan aplikasi (dari README akar dan uji pra-demo 18 November)

Dijalankan dari folder `skripsi-postur-gym` memakai PowerShell. Rujukan lengkap ada di [README.md](../../README.md).

| Langkah | Perintah atau tindakan | Catatan |
|---|---|---|
| 1 | Tutup server lama (port 8600 harus kosong) | |
| 2 | `venv\Scripts\python.exe client_pipeline\webapp\app.py` | Tunggu tulisan "Jalan di http://localhost:8600". Bila Windows Firewall bertanya, pilih jaringan pribadi. |
| 3 | Buka Chrome ke `http://localhost:8600` | Tunggu tombol "Mulai Kamera" aktif (±5 sampai 6 detik). Halaman memuat pustaka dari internet saat pertama dibuka. |
| 4 | Pilih latihan, tekan **Mulai Kamera**, tekan **Stop** saat selesai | Model dibaca ulang tiap sesi baru. |
| 5 | Mode unggah: isi hitung mundur **0** di Pengaturan | Bila tidak, 5 detik pertama video terbuang. |
| 6 | Selesai merekam: Ctrl+C di terminal | |

**Jangan dijalankan saat demo:** skrip pelatihan (`build_dataset.py`, `train_model.py`). Keduanya menimpa model dan scaler resmi (lihat peringatan di [BAHAN_SIDANG.md](BAHAN_SIDANG.md)).

## B1 Sisi browser

**Kotak Gambar 3.3 (sisi client):** Input Kamera / Upload Video, Deteksi Objek Manusia dengan YOLO11n, Crop Area Manusia Berdasarkan Bounding Box, Ekstraksi 33 Landmark dengan MediaPipe, dan Kirim Data Landmark ke Server melalui WebSocket.

**Buku:** 3.3.3.2 [buku hlm 36-38](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45), Tabel 3.5 [buku hlm 38-39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=47), Tabel 3.4 [buku hlm 35](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=44), Tabel 3.3 [buku hlm 31](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=40), arsitektur 3.3.2 [buku hlm 32](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=41).

**Kode:** [index.html](../../client_pipeline/webapp/frontend/index.html), [yolo.js](../../client_pipeline/webapp/frontend/yolo.js), [crop.js](../../client_pipeline/webapp/frontend/crop.js), [app.py](../../client_pipeline/webapp/app.py).

### Peta buku → kode (sesuai buku)

| # | Kalimat buku (hlm) | Kode | Cocok? |
|---|---|---|---|
| 1 | "Proses dimulai pada sisi client dengan mendeteksi objek manusia menggunakan YOLO11n yang dijalankan pada browser." ([buku hlm 36-37](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45)) | [index.html:1083-1094](../../client_pipeline/webapp/frontend/index.html#L1083-L1094), [yolo.js:134-144](../../client_pipeline/webapp/frontend/yolo.js#L134-L144) | sama |
| 2 | "area manusia yang terdeteksi dilakukan proses crop dan digunakan sebagai input MediaPipe untuk mengekstraksi 33 landmark tubuh pada setiap frame" ([buku hlm 37](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=46)) | [index.html:1104-1124](../../client_pipeline/webapp/frontend/index.html#L1104-L1124), [crop.js:4-32](../../client_pipeline/webapp/frontend/crop.js#L4-L32) | sama |
| 3 | "Data landmark yang terdiri dari nilai x, y, z, dan visibility kemudian dikirim ke server melalui WebSocket." ([buku hlm 37](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=46)) | isi pesan [index.html:1124](../../client_pipeline/webapp/frontend/index.html#L1124), pengiriman [index.html:1008-1020](../../client_pipeline/webapp/frontend/index.html#L1008-L1020) | sama |
| 4 | "YOLO11n menggunakan nilai confidence 0,7 untuk menyaring hasil deteksi yang memiliki tingkat keyakinan rendah. Non-Maximum Suppression (NMS) IoU sebesar 0,45 digunakan untuk menghilangkan hasil deteksi yang saling tumpang tindih." ([buku hlm 38](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=47)) | [yolo.js:134](../../client_pipeline/webapp/frontend/yolo.js#L134), [index.html:1090](../../client_pipeline/webapp/frontend/index.html#L1090), NMS [yolo.js:50-65](../../client_pipeline/webapp/frontend/yolo.js#L50-L65) | sama |
| 5 | "Setiap kali YOLO mendeteksi orang, sistem menggunakan bounding box yang dihasilkan untuk memproses lima frame berikutnya sebelum YOLO melakukan deteksi ulang." ([buku hlm 38](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=47)) | [index.html:378](../../client_pipeline/webapp/frontend/index.html#L378), [index.html:1086-1094](../../client_pipeline/webapp/frontend/index.html#L1086-L1094) | sama |
| 6 | "Model YOLO11n dijalankan dalam format ONNX dengan ukuran input 640." ([buku hlm 38](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=47)) | [index.html:749](../../client_pipeline/webapp/frontend/index.html#L749), letterbox [yolo.js:4-22](../../client_pipeline/webapp/frontend/yolo.js#L4-L22) | sama; letterbox **tidak ada di buku (fakta kode)** |
| 7 | "MediaPipe menggunakan GPU apabila tersedia dan menggunakan CPU apabila pemrosesan melalui GPU tidak tersedia." ([buku hlm 38](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=47)) | [index.html:756-774](../../client_pipeline/webapp/frontend/index.html#L756-L774) | sama |
| 8 | Tabel 3.5: WebSocket frame rate sistem, nilai "Maksimal 30 FPS" ([buku hlm 38](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=47)) | [index.html:360](../../client_pipeline/webapp/frontend/index.html#L360), [index.html:1009](../../client_pipeline/webapp/frontend/index.html#L1009) | sama |
| 9 | "Dengan demikian, video tidak perlu dikirim dan diproses seluruhnya pada sisi server." ([buku hlm 32](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=41)) | [index.html:1018](../../client_pipeline/webapp/frontend/index.html#L1018), [app.py:59-61](../../client_pipeline/webapp/app.py#L59-L61) | sama |
| 10 | Tabel 3.4: Crop Padding 0,75 dan rasio 9:16 ([buku hlm 35](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=44)) | [index.html:1106](../../client_pipeline/webapp/frontend/index.html#L1106) | sama; beda kecil lawan pelatihan di bagian Catatan istilah |

Yang dikerjakan kode tetapi **tidak ada di buku (fakta kode)**: resolusi kerja 720 piksel, letterbox, kamera depan, versi ONNX Runtime Web, dan ambang MediaPipe bawaan (rincian di Tabel parameter).

### Lima kotak sisi client

Sisi client di Gambar 3.3 terdiri dari lima kotak berurutan. Selama sesi berjalan, urutan ini diulang di setiap frame ("Frame Berikutnya" pada gambar).

| Kotak Gambar 3.3 | Yang terjadi | Parameter (buku) | Kode |
|---|---|---|---|
| 1. Input Kamera / Upload Video | Kamera depan lewat `getUserMedia`, atau video unggahan yang diputar biasa. Frame diperkecil bila sisi terpanjang lebih dari 720 piksel. | maksimal 30 FPS (Tabel 3.5) | [index.html:967-982](../../client_pipeline/webapp/frontend/index.html#L967-L982), [:836-872](../../client_pipeline/webapp/frontend/index.html#L836-L872), [:984-993](../../client_pipeline/webapp/frontend/index.html#L984-L993), [:383-401](../../client_pipeline/webapp/frontend/index.html#L383-L401) |
| 2. Deteksi Objek Manusia dengan YOLO11n | Model ONNX input 640 memeriksa 8.400 kandidat. Skor di bawah 0,7 dibuang, kotak bertumpuk dibuang NMS 0,45, lalu satu kotak berskor tertinggi dipilih. Kotak dipakai ulang untuk 5 frame berikutnya. | ONNX, 640, confidence 0,7, NMS IoU 0,45, deteksi ulang setelah 5 frame (Tabel 3.5) | [yolo.js:68-106](../../client_pipeline/webapp/frontend/yolo.js#L68-L106), [index.html:1083-1094](../../client_pipeline/webapp/frontend/index.html#L1083-L1094) |
| 3. Crop Area Manusia Berdasarkan Bounding Box | Kotak diperbesar (padding 0,75, rasio 9:16, dipotong di tepi frame) lalu area itu disalin ke kanvas. Aturannya sama dengan tahap pelatihan (A1). | padding 0,75 dan rasio 9:16 (Tabel 3.4) | [index.html:1104-1124](../../client_pipeline/webapp/frontend/index.html#L1104-L1124), [crop.js:4-32](../../client_pipeline/webapp/frontend/crop.js#L4-L32) |
| 4. Ekstraksi 33 Landmark dengan MediaPipe | Potongan dimasukkan ke MediaPipe yang mengeluarkan 33 titik `[x, y, z, visibility]`. | 33 landmark; GPU dengan cadangan CPU (Tabel 3.5) | [index.html:1104-1124](../../client_pipeline/webapp/frontend/index.html#L1104-L1124), [:756-774](../../client_pipeline/webapp/frontend/index.html#L756-L774) |
| 5. Kirim Data Landmark ke Server melalui WebSocket | Satu pesan JSON `{type, landmarks, t, fps}` dikirim paling cepat tiap 33 ms. Videonya tidak ikut dikirim. | x, y, z, visibility, timestamp; maksimal 30 FPS (Tabel 3.5) | [index.html:1008-1020](../../client_pipeline/webapp/frontend/index.html#L1008-L1020) |

Rincian kotak 2 sampai 4 ada pada Kode inti di bawah. Kotak 1 dan 5 adalah bagian pendukung (kamera, jaringan) dan dijawab singkat di [Blok pendukung](#blok-pendukung-bukan-inti-ai).

### Pertanyaan pembuka

**Dosen:** "Apa yang dikerjakan browser sebelum data sampai ke server?"

> **Lisan:** Browser membaca kamera atau video yang diunggah. YOLO11n mencari orang dan kotaknya dipakai ulang untuk lima frame berikutnya. Kotak itu diperbesar lalu dipotong dengan aturan yang sama seperti saat pelatihan. Potongan masuk ke MediaPipe yang mengeluarkan 33 titik tubuh. Yang dikirim ke server hanya titik lewat WebSocket dan videonya tetap di browser.

### Alur

1. **Muat model sekali di awal** ([index.html:743-786](../../client_pipeline/webapp/frontend/index.html#L743-L786)). YOLO ONNX 640 memakai WebGPU dengan cadangan WASM. MediaPipe full memakai GPU dengan cadangan CPU. Bila gagal dicoba ulang sampai 5 kali, lalu model dipanaskan dengan gambar kosong.
2. **Tekan Mulai.** WebSocket dibuka ke alamat halaman yang sama, browser kirim `init` (latihan dan hitung mundur), lalu server membalas `ready` ([index.html:682-719](../../client_pipeline/webapp/frontend/index.html#L682-L719), [app.py:44-57](../../client_pipeline/webapp/app.py#L44-L57)).
3. **Sumber gambar:** kamera depan lewat `getUserMedia`, atau video unggahan yang diputar biasa ([index.html:967-982](../../client_pipeline/webapp/frontend/index.html#L967-L982), [index.html:836-872](../../client_pipeline/webapp/frontend/index.html#L836-L872)).
4. **Satu frame diproses per putaran** ([index.html:984-993](../../client_pipeline/webapp/frontend/index.html#L984-L993)):
   - Diperkecil bila sisi terpanjang lebih dari 720 piksel.
   - YOLO jalan, atau kotak lama dipakai ulang.
   - Kotak diperbesar lalu dipotong dengan `expandBbox`.
   - MediaPipe `detectForVideo` menghasilkan 33 titik.
5. **Kirim ke server** paling cepat tiap 33 ms, jadi maksimal 30 pesan per detik ([index.html:1008-1020](../../client_pipeline/webapp/frontend/index.html#L1008-L1020)).
6. Server membalas `result` untuk tiap pesan. Itu dibahas di B2 sampai B5.

### Masuk dan keluar (contoh nyata, squat_correct_p1_left45 frame 60)

| | Isi |
|---|---|
| **Masuk** | Frame 1080 x 1920, diperkecil menjadi **405 x 720** (`dispScale` 2,6667) |
| **Letterbox** | scale 0,888889; isi 360 x 640; tepi kiri dan kanan masing-masing 140 piksel |
| **YOLO** | 10 kandidat berskor ≥ 0,7 → NMS 0,45 → **1 kotak** (skor 0,873). Di ruang 640: (230,9; 180,8; 429,7; 575,6). Di ruang kerja: (102,3; 203,4; 325,9; 647,5) |
| **Crop** | Seluruh bingkai `[0, 0, 405, 720]` |
| **Keluar** | Pesan JSON 2.669 byte (±2,6 KB): `{"type":"landmarks","landmarks":[[x,y,z,v] x 33],"t":12.3457,"fps":30}` |

Dua titik pertama pada pesan itu:
- Hidung: `[0,647792; 0,379596; -0,498047; 0,999958]`
- Mata dalam kiri: `[0,655180; 0,365251; -0,466690; 0,999921]`

(Kotak YOLO di atas dari replika Python pada berkas ONNX yang sama, bukan dari browser asli.)

### Kode inti 1: YOLO dipakai ulang lima frame

**Tujuan:** menghemat waktu. YOLO bagian paling lama, jadi tidak dijalankan di setiap frame.

[index.html:1083-1094](../../client_pipeline/webapp/frontend/index.html#L1083-L1094)
```js
  const { source: procSource, w: procW, h: procH, dispScale } = getProcessingFrame(video);
  let det;
  let ranRealDetect = false;
  if (cachedDet && framesSinceDetect < YOLO_REDETECT_EVERY) {
    det = cachedDet;
    framesSinceDetect++;
  } else {
    det = await yolo.detect(procSource, procW, procH, 0.7, 0.45);
    cachedDet = det;
    framesSinceDetect = 0;
    ranRealDetect = true;
  }
```
**Urutan baca:**
1. `cachedDet` adalah kotak terakhir.
2. Bila ada dan `framesSinceDetect < 5`, kotak dipakai ulang dan hitungannya naik.
3. Selain itu YOLO jalan lagi dengan confidence 0,7 dan NMS 0,45, lalu hasilnya disimpan dan hitungan kembali 0.
4. Satu deteksi diikuti 5 frame pakai ulang, jadi YOLO jalan **1 dari 6 frame**.
5. Bila tidak ada orang, `cachedDet` kosong dan YOLO diulang di setiap frame sampai orang ditemukan.

### Kode inti 2: potong lalu MediaPipe

**Tujuan:** memotong area orang dengan aturan latih lalu mengambil 33 titik.

[index.html:1104-1124](../../client_pipeline/webapp/frontend/index.html#L1104-L1124)
```js
  if (det) {
    // koordinat di ruang procSource (kecil); dikali dispScale hanya untuk menggambar overlay
    const cropBox = expandBbox(det.box, 0.75, procW, procH);
    const [cx1, cy1, cx2, cy2] = cropBox;
    const cropW = cx2 - cx1;
    const cropH = cy2 - cy1;

    if (cropW > 0 && cropH > 0) {
      cropCanvas.width = cropW;
      cropCanvas.height = cropH;
      cropCtx.drawImage(procSource, cx1, cy1, cropW, cropH, 0, 0, cropW, cropH);
      const t2 = performance.now();
      timingLog.crop.push(t2 - t1);

      const result = poseLandmarker.detectForVideo(cropCanvas, mediapipeTimestampMs ?? performance.now());
      const t3 = performance.now();
      timingLog.pose.push(t3 - t2);

      if (result.landmarks && result.landmarks.length > 0) {
        const lm = result.landmarks[0];
        landmarksForBackend = lm.map((l) => [l.x, l.y, l.z, l.visibility]);
```
**Urutan baca:**
1. `if (det)` artinya hanya bila ada orang.
2. `expandBbox(..., 0.75, ...)` memperbesar kotak (padding 0,75, rasio 9:16, batas bingkai), sama seperti A1.
3. `drawImage` menyalin area itu ke kanvas potongan.
4. `detectForVideo` memberi 33 titik, dengan stempel waktu `performance.now()`.
5. `lm.map` mengubahnya menjadi daftar `[x, y, z, visibility]`.
6. Bila tidak ada orang, `landmarksForBackend` tetap `null`.

### Kode inti 3: membaca keluaran YOLO

**Tujuan:** dari 8.400 kandidat memilih satu kotak orang lalu mengembalikannya ke ukuran frame.

[yolo.js:68-106](../../client_pipeline/webapp/frontend/yolo.js#L68-L106)
```js
function decodePersonBox(output, scale, padX, padY, origW, origH, confThreshold, iouThreshold) {
  const dims = output.dims;
  const numAttrs = dims[1];
  const numBoxes = dims[2];
  const data = output.data;

  const boxes = [];
  const scores = [];
  for (let i = 0; i < numBoxes; i++) {
    const cx = data[0 * numBoxes + i];
    const cy = data[1 * numBoxes + i];
    const w = data[2 * numBoxes + i];
    const h = data[3 * numBoxes + i];
    const personScore = data[(4 + PERSON_CLASS) * numBoxes + i];
    if (personScore < confThreshold) continue;
    boxes.push([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2]);
    scores.push(personScore);
  }

  if (boxes.length === 0) return null;

  const keep = nms(boxes, scores, iouThreshold);
  let bestIdx = keep[0];
  for (const i of keep) {
    if (scores[i] > scores[bestIdx]) bestIdx = i;
  }

  let [x1, y1, x2, y2] = boxes[bestIdx];
  x1 = (x1 - padX) / scale;
  y1 = (y1 - padY) / scale;
  x2 = (x2 - padX) / scale;
  y2 = (y2 - padY) / scale;
  x1 = Math.max(0, Math.min(origW, x1));
  y1 = Math.max(0, Math.min(origH, y1));
  x2 = Math.max(0, Math.min(origW, x2));
  y2 = Math.max(0, Math.min(origH, y2));

  return { box: [x1, y1, x2, y2], score: scores[bestIdx] };
}
```
**Urutan baca:**
1. Keluaran berbentuk 84 x 8400. Empat baris pertama adalah pusat x, pusat y, lebar, dan tinggi. Baris kelima adalah skor "orang" (kelas 0).
2. Loop memeriksa 8.400 kandidat. Skor di bawah 0,7 dilewati, sisanya diubah menjadi sudut kiri-atas dan kanan-bawah.
3. Bila tak ada yang lolos, hasilnya `null`.
4. `nms` membuang kotak yang bertumpuk lebih dari 0,45, lalu dipilih skor tertinggi.
5. Koordinat dikurangi tepi letterbox, dibagi `scale`, dan dipotong di batas frame.

Fungsi pendukung: `letterbox` ([yolo.js:4-22](../../client_pipeline/webapp/frontend/yolo.js#L4-L22)), `nms` ([yolo.js:50-65](../../client_pipeline/webapp/frontend/yolo.js#L50-L65)), dan `detect` ([yolo.js:134-144](../../client_pipeline/webapp/frontend/yolo.js#L134-L144)).

### Tabel parameter

**Dari Tabel 3.5 ([buku hlm 38](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=47)):**

| Parameter | Nilai buku | Baris kode |
|---|---|---|
| YOLO11n format | ONNX | [index.html:749](../../client_pipeline/webapp/frontend/index.html#L749) |
| Input model | 640 | [index.html:749](../../client_pipeline/webapp/frontend/index.html#L749), [yolo.js:4-22](../../client_pipeline/webapp/frontend/yolo.js#L4-L22) |
| Confidence | 0,7 | [yolo.js:134](../../client_pipeline/webapp/frontend/yolo.js#L134), [index.html:1090](../../client_pipeline/webapp/frontend/index.html#L1090) |
| NMS IoU | 0,45 | [yolo.js:134](../../client_pipeline/webapp/frontend/yolo.js#L134), [index.html:1090](../../client_pipeline/webapp/frontend/index.html#L1090) |
| Deteksi ulang | setelah 5 frame | [index.html:378](../../client_pipeline/webapp/frontend/index.html#L378), [index.html:1086](../../client_pipeline/webapp/frontend/index.html#L1086) |
| MediaPipe 33 landmark | 33 | [index.html:1124](../../client_pipeline/webapp/frontend/index.html#L1124) |
| MediaPipe pemrosesan | GPU, cadangan CPU | [index.html:756-774](../../client_pipeline/webapp/frontend/index.html#L756-L774) |
| WebSocket data | x, y, z, visibility, timestamp | [index.html:1018](../../client_pipeline/webapp/frontend/index.html#L1018) |
| WebSocket frame rate | maksimal 30 FPS | [index.html:360](../../client_pipeline/webapp/frontend/index.html#L360), [index.html:1009](../../client_pipeline/webapp/frontend/index.html#L1009) |

**Yang tidak ada di Tabel 3.5 (jawab sebagai fakta kode):**
- Padding 0,75 dan rasio 9:16 adalah nilai Tabel 3.4 yang dipakai lagi ([index.html:1106](../../client_pipeline/webapp/frontend/index.html#L1106)).
- Resolusi kerja maksimal 720 piksel ([index.html:383](../../client_pipeline/webapp/frontend/index.html#L383)). Kata "720" nol kali muncul di PDF.
- Mode VIDEO dan `numPoses` 1 ([index.html:761-762](../../client_pipeline/webapp/frontend/index.html#L761-L762)).
- Ambang MediaPipe tidak ditulis di kode. Bawaannya 0,5, tercantum di paket JS 0.10.14.
- ONNX Runtime Web 1.30.0 ([yolo.js:114](../../client_pipeline/webapp/frontend/yolo.js#L114)).
- Kamera depan ([index.html:971](../../client_pipeline/webapp/frontend/index.html#L971)).

### Angka nyata (uji 17 November, Chrome di laptop, hitungan tambahan)

| Angka | Nilai |
|---|---|
| Muat halaman dan model | 5,4 sampai 10,7 detik; YOLO WebGPU, MediaPipe GPU |
| Waktu per tahap | YOLO nyata 23,3 ms; rata-rata semua frame 4,0 ms; crop 0,0 ms; pose 7,2 ms; 87,5 FPS |
| Kamera dengan video orang | 85 sampai 92 FPS |
| Resmi, Tabel 4.8 ([buku hlm 57](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=66)) | YOLO11n 27,3 ms per frame di browser laptop peneliti; ketepatan 97,8 persen (88/90) |
| Ukuran satu pesan | 2.669 byte; 30 pesan per detik ≈ 78 KB per detik |
| YOLO .pt lawan ONNX (bukan pengujian di buku) | selisih keluaran maksimal 0,031 piksel; crop identik 16 dari 17 frame, beda maksimal 3 piksel |

### Cara hitung

**1. Letterbox dan balik ke frame (titik).**
- scale = min(640/405; 640/720) = min(1,5802; 0,8889) = **0,8889**.
- Lebar isi 405 x 0,8889 = 360; tinggi 720 x 0,8889 = 640; tepi kiri = (640 - 360)/2 = **140**.
- Kembali ke frame: x1 = (230,9 - 140)/0,8889 = **102,3**; y1 = 180,8/0,8889 = **203,4**; x2 = (429,7 - 140)/0,8889 = **325,9**; y2 = 575,6/0,8889 = **647,5**.

**2. NMS dengan IoU.** IoU = luas irisan dibagi luas gabungan. Kotak A (0, 0, 10, 10) dan B (5, 0, 15, 10): irisan 5 x 10 = 50, gabungan 100 + 100 - 50 = 150, jadi IoU 0,333 dan keduanya dipertahankan. Kotak B' (2, 0, 12, 10): irisan 80, gabungan 120, IoU 0,667 lebih besar dari 0,45, jadi yang skornya lebih rendah dibuang.

**3. `expandBbox` JS lawan Python.** Kotak kerja (150, 263, 240, 488) pada bingkai 405 x 720:
- **JS:** padding 67,5 dan 168,75 (pecahan) memberi (82,5; 94,25; 307,5; 656,75); lebar 225 dan tinggi 562,5, rasio 0,4. Lebar baru 562,5 x 0,5625 = 316,41, jadi x1 = 195 - 158,20 = 36,80 dan x2 = 353,20. Dibulatkan: **[37, 94, 353, 657]**.
- **Python:** padding dipotong ke bilangan bulat (67 dan 168). Hasilnya **(37, 95, 353, 656)**. Selisihnya 1 piksel di atas dan bawah.

**4. Siklus YOLO 1 per 6 frame.** Rata-rata semua frame = 23,3/6 = **3,9 ms**, cocok dengan 4,0 ms terukur. Kalau 1 per 5 hasilnya 4,7 ms (tidak cocok).

**5. Durasi window.** Window = 15 pesan terakhir. Bila 30 pesan per detik maka 0,5 detik; bila hanya 20 pesan per detik maka 0,75 detik (log uji E2 pernah mencatat ±0,73 detik).

### Tanya-jawab B1

| # Pertanyaan | Jawaban lisan | Bukti kode | Bukti buku |
|---|---|---|---|
| **B1.1** Kenapa YOLO dan MediaPipe di browser dan bukan di server? | Supaya video tidak perlu dikirim. Yang dikirim hanya titik tubuh sehingga data yang lewat jaringan kecil. | [index.html:1018](../../client_pipeline/webapp/frontend/index.html#L1018); [app.py:59-61](../../client_pipeline/webapp/app.py#L59-L61) | [buku hlm 32](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=41): "video tidak perlu dikirim dan diproses seluruhnya pada sisi server" |
| **B1.3** Apa isi pesan yang dikirim? | Satu pesan berisi 33 titik dan tiap titik punya x dan y dan z serta visibility. Ditambah waktu t dalam detik dan angka fps 30. | [index.html:1018](../../client_pipeline/webapp/frontend/index.html#L1018); [index.html:1124](../../client_pipeline/webapp/frontend/index.html#L1124) | Tabel 3.5: "x, y, z, visibility, dan timestamp" |
| **B1.4** Kenapa YOLO tidak di setiap frame? | Setelah YOLO menemukan orang kotaknya dipakai ulang untuk lima frame berikutnya. Itu menghemat waktu karena YOLO bagian yang paling lama. Alasan angka lima tidak ada di buku. | [index.html:378](../../client_pipeline/webapp/frontend/index.html#L378); [index.html:1086-1094](../../client_pipeline/webapp/frontend/index.html#L1086-L1094) | [buku hlm 38](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=47): "memproses lima frame berikutnya sebelum YOLO melakukan deteksi ulang"; Tabel 3.5 |
| **B1.5** Bagaimana kalau orang bergerak dalam lima frame itu? | Potongan dibuat longgar dengan padding 0,75 supaya orang tetap berada di dalamnya. Efeknya belum kami uji terpisah. | [index.html:1106](../../client_pipeline/webapp/frontend/index.html#L1106); [crop.js:4-32](../../client_pipeline/webapp/frontend/crop.js#L4-L32) | Tabel 3.4 (padding 0,75); efeknya **tidak ada di buku** |
| **B1.6** Bagaimana kalau tidak ada orang? | Kotak kosong sehingga MediaPipe tidak dijalankan. Pesan tetap dikirim dengan titik kosong dan server menandainya tidak lengkap. YOLO lalu dicoba lagi pada frame berikutnya. | [index.html:1101-1104](../../client_pipeline/webapp/frontend/index.html#L1101-L1104); [index.html:1086](../../client_pipeline/webapp/frontend/index.html#L1086) | [buku hlm 37](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=46): fitur tidak valid, window tidak dipakai (dibahas di B2) |
| **B1.7** Bagaimana kalau ada banyak orang? | Hanya satu kotak yang dipakai yaitu yang skornya tertinggi. MediaPipe juga diatur untuk satu orang. | [yolo.js:89-93](../../client_pipeline/webapp/frontend/yolo.js#L89-L93); [index.html:762](../../client_pipeline/webapp/frontend/index.html#L762) | Tabel 3.4 (jumlah orang 1); cara memilih kotak **tidak ada di buku** |
| **B1.8** Apa itu NMS dan kenapa 0,45? | NMS membuang kotak yang saling tumpang tindih. Yang tersisa satu kotak terbaik untuk tiap orang. Angka 0,45 adalah batas tumpang tindihnya. | [yolo.js:50-65](../../client_pipeline/webapp/frontend/yolo.js#L50-L65); [index.html:1090](../../client_pipeline/webapp/frontend/index.html#L1090) | [buku hlm 38](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=47): "(NMS) IoU sebesar 0,45 digunakan untuk menghilangkan hasil deteksi yang saling tumpang tindih"; alasan angka **tidak ada di buku** |
| **B1.9** Kenapa confidence 0,7? | Nilainya sama dengan saat pelatihan. Kotak dengan keyakinan di bawah 0,7 diabaikan. Alasan angkanya tidak ada di buku. | [yolo.js:134](../../client_pipeline/webapp/frontend/yolo.js#L134); [index.html:1090](../../client_pipeline/webapp/frontend/index.html#L1090) | Tabel 3.5 dan Tabel 3.4 (nilai saja) |
| **B1.10** Apa itu ONNX dan kenapa bukan berkas .pt? | Browser tidak bisa menjalankan berkas .pt. Karena itu model YOLO11n yang sama diekspor ke format ONNX lalu dijalankan dengan ONNX Runtime Web. | [yolo.js:108-130](../../client_pipeline/webapp/frontend/yolo.js#L108-L130); [index.html:749](../../client_pipeline/webapp/frontend/index.html#L749) | Tabel 3.5 (format ONNX, input 640); Tabel 3.3 [buku hlm 31](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=40); kalimat browser tidak bisa .pt adalah pengetahuan umum |
| **B1.11** Apa itu letterbox dan input 640? | Frame diubah menjadi kotak 640 kali 640 dengan tepi abu-abu supaya bentuk orang tidak melar. Setelah YOLO selesai kotaknya dikembalikan ke ukuran frame. | [yolo.js:4-22](../../client_pipeline/webapp/frontend/yolo.js#L4-L22); [yolo.js:95-103](../../client_pipeline/webapp/frontend/yolo.js#L95-L103) | Tabel 3.5 (input 640); letterbox **tidak ada di buku** |
| **B1.12** Kenapa ada WebGPU dan WASM, GPU dan CPU? | Aplikasi memakai GPU bila tersedia. Bila tidak ada atau gagal ia otomatis pindah ke CPU supaya tetap jalan di perangkat yang berbeda. | [yolo.js:118-129](../../client_pipeline/webapp/frontend/yolo.js#L118-L129); [index.html:756-774](../../client_pipeline/webapp/frontend/index.html#L756-L774) | [buku hlm 38](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=47): "MediaPipe menggunakan GPU apabila tersedia dan menggunakan CPU apabila ... tidak tersedia"; bagian YOLO **tidak ada di buku** |
| **B1.13** Apakah potongan di browser sama dengan saat pelatihan? | Rumusnya sama yaitu padding 0,75 dan rasio 9 banding 16. Bedanya kecil karena browser tidak membulatkan padding. Selisihnya sekitar satu piksel. | [crop.js:4-32](../../client_pipeline/webapp/frontend/crop.js#L4-L32); [yolo_detector.py:45-71](../../src/detection/yolo_detector.py#L45-L71) | komentar crop.js: sama dengan expand_bbox di Python; selisih adalah hitungan tambahan |
| **B1.14** Kenapa frame diperkecil sampai sisi panjang 720? | Itu resolusi kerja untuk YOLO dan MediaPipe dan bukan resolusi tampilan. Alasan pastinya tidak tertulis. Dugaan kami untuk menekan beban hitung dan dampak akurasinya belum diuji terpisah. | [index.html:383-401](../../client_pipeline/webapp/frontend/index.html#L383-L401) | **tidak ada di buku** |
| **B1.15** Apa bedanya kamera dan unggah video? | Keduanya memakai fungsi yang sama untuk memproses satu frame. Kamera menunggu pengukuran kecepatan dulu sebelum mengirim. Unggah video langsung mengirim. | [index.html:1010](../../client_pipeline/webapp/frontend/index.html#L1010); [index.html:836-872](../../client_pipeline/webapp/frontend/index.html#L836-L872) | [buku hlm 58](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=67): "Alur pemrosesan Unggah Video sama dengan kamera langsung" |
| **B1.16** Bagaimana kalau FPS di bawah 30? | Pesan dikirim lebih jarang dan sebagian frame terlewati. Server tetap memakai 15 pesan terakhir sebagai satu window. Karena itu durasinya bisa lebih panjang dari 0,5 detik. | [index.html:1009-1011](../../client_pipeline/webapp/frontend/index.html#L1009-L1011); [landmark_pipeline.py:125-131](../../client_pipeline/webapp/backend/landmark_pipeline.py#L125-L131) | [buku hlm 58](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=67): "sebagian frame dapat terlewati"; Tabel 3.5 (maksimal 30 FPS) |
| **B1.17** Kenapa fps selalu dikirim 30? | Server memakai angka itu untuk menentukan panjang window yaitu 30 kali 0,5 sama dengan 15. Waktu nyata dikirim terpisah sebagai t. | [index.html:1018](../../client_pipeline/webapp/frontend/index.html#L1018); [landmark_pipeline.py:130](../../client_pipeline/webapp/backend/landmark_pipeline.py#L130) | **tidak ada di buku** |

### Blok pendukung (bukan inti AI)

Bagian ini memuat hal yang **bukan inti AI**: jaringan, kamera, pustaka, dan keamanan browser. Jawablah singkat dan jujur. Sebagian besar **tidak ada di buku**, dan itu wajar karena bukan bagian rancangan metode. Nomor pertanyaan tetap sama dengan sebelumnya supaya rujukan silang di B2 sampai B5 tetap benar.

| # Pertanyaan | Jawaban lisan | Bukti kode | Bukti buku |
|---|---|---|---|
| **B1.2** Apa itu WebSocket dan kenapa dipakai? | WebSocket adalah koneksi dua arah yang tetap terbuka. Browser mengirim titik tiap frame dan server langsung membalas hasilnya tanpa membuka sambungan baru. | [index.html:671-680](../../client_pipeline/webapp/frontend/index.html#L671-L680); [app.py:44-69](../../client_pipeline/webapp/app.py#L44-L69) | [buku hlm 37](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=46) dan Tabel 3.5; alasan memilihnya **tidak ada di buku** |
| **B1.18** Kenapa memuat pustaka dari internet? | ONNX Runtime Web dan MediaPipe dimuat dari CDN saat aplikasi dibuka. Pemuatan pertama butuh internet dan setelahnya bisa dari cache. Bila unduhan gagal aplikasi mencoba lagi sampai lima kali. | [yolo.js:114](../../client_pipeline/webapp/frontend/yolo.js#L114); [index.html:238](../../client_pipeline/webapp/frontend/index.html#L238); [index.html:721-741](../../client_pipeline/webapp/frontend/index.html#L721-L741) | Tabel 3.3 [buku hlm 31](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=40) (CDN); uji offline 17 Nov |
| **B1.19** Kenapa server memberi header COOP dan COEP? | Header itu mengaktifkan isolasi lintas asal di browser. Dengan itu ONNX Runtime bisa memakai banyak thread. Hal ini pengetahuan umum dan tidak dibahas di buku. | [app.py:33-34](../../client_pipeline/webapp/app.py#L33-L34); [yolo.js:115](../../client_pipeline/webapp/frontend/yolo.js#L115) | **tidak ada di buku** |
| **B1.20** Kamera mana yang dipakai di HP? | Aplikasi meminta kamera depan. Untuk kamera belakang gunakan fitur unggah video. | [index.html:970-973](../../client_pipeline/webapp/frontend/index.html#L970-L973) | **tidak ada di buku** |
| **B1.21** Apa fungsi init dan ready? | Init mengirim jenis latihan dan lama hitung mundur. Server lalu memuat model latihan itu dan membalas ready. | [index.html:717](../../client_pipeline/webapp/frontend/index.html#L717); [app.py:50-57](../../client_pipeline/webapp/app.py#L50-L57) | [buku hlm 32](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=41) (satu model per latihan) |
| **B1.22** Bagaimana pesan dikirim ke server? | Browser mengirim satu pesan per frame paling cepat tiap 33 milidetik jadi maksimal 30 per detik. Mode kamera menunggu pengukuran kecepatan dulu dan mode unggah langsung mengirim. Isi pesan 33 titik dan waktu t dan fps 30. | [index.html:1008-1020](../../client_pipeline/webapp/frontend/index.html#L1008-L1020) | Tabel 3.5 [buku hlm 38](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=47) (data yang dikirim; maksimal 30 FPS) |

### Peta cakupan B1

| Elemen | Pertanyaan |
|---|---|
| Muat model, GPU/CPU, WebGPU/WASM, retry, CDN | B1.12, pendukung B1.18 |
| Resolusi kerja 720 | B1.14 |
| YOLO dipakai ulang 5 frame, tanpa orang | B1.4, B1.5, B1.6 |
| ONNX, letterbox, decode, NMS, confidence | B1.8, B1.9, B1.10, B1.11 |
| Satu atau banyak orang | B1.7 |
| `expandBbox` dan crop | B1.5, B1.13 |
| MediaPipe dan isi pesan | B1.3 |
| Batas 30 FPS, `t`, `fps` | B1.15, B1.16, B1.17 |
| WebSocket, `init` dan `ready` | B1.1, pendukung B1.2 dan B1.21 |
| Kamera lawan unggah | B1.15, pendukung B1.20 |
| `app.py` (halaman statis dan header) | pendukung B1.19 |
| Pengiriman pesan | pendukung B1.22 |

### Catatan istilah

| Istilah | Arti |
|---|---|
| ONNX | Format berkas model yang bisa dijalankan di banyak tempat, termasuk browser. |
| ONNX Runtime Web | Pustaka yang menjalankan model ONNX di browser. |
| WebGPU, WASM | Dua cara browser menghitung: lewat kartu grafis atau lewat program CPU. |
| GPU dan CPU | Kartu grafis dan prosesor utama. |
| WebSocket | Koneksi dua arah yang tetap terbuka antara browser dan server. |
| JSON | Format teks untuk data terstruktur. Pesan ke server memakainya. |
| Letterbox | Mengecilkan gambar ke kotak 640 dengan tepi abu-abu tanpa mengubah bentuk. |
| NMS dan IoU | Cara membuang kotak kembar. IoU = irisan dibagi gabungan dua kotak. |
| Canvas | Kanvas gambar di halaman web tempat frame dipotong dan digambar. |
| `t` dan `fps` | Detik sejak sesi mulai, dan angka 30 yang dipakai server untuk panjang window. |
| CDN | Server di internet tempat pustaka diunduh saat halaman dibuka. |
| Cache | Salinan berkas yang disimpan browser supaya tidak diunduh lagi. |
| COOP dan COEP | Header keamanan yang mengaktifkan banyak thread pada ONNX Runtime di browser. |
| `null` | Nilai kosong di JavaScript. Dipakai bila tidak ada orang. |

**Beda kecil lawan pelatihan** (jawab jujur bila ditanya):
- padding tidak dibulatkan
- frame diperkecil ke 720
- YOLO jalan 1 dari 6 frame
- ONNX lawan .pt

Efek tiap beda tidak diuji terpisah. Buktinya ujung ke ujung adalah pengujian orang baru.

## B2 Sisi server dari titik ke kelas postur

**Kotak Gambar 3.3 (sisi server):** "Hitung Joint Angle pada Server", "Simpan Data ke Buffer Sliding Window", "15 Frame Terkumpul?", "Pembentukan 363 Fitur", "363 Fitur Valid?", "Window Tidak Diprediksi", "Prediksi Random Forest Sesuai Jenis Latihan", dan "Hasil Klasifikasi". Normalisasi tidak digambar karena terjadi di dalam model ([buku hlm 32](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=41)). Kotak sesudahnya, "Teruskan Hasil ke Evaluasi Siklus", adalah [B4](#b4-evaluasi-siklus-gerakan).

**Buku:** 3.3.3.2 [buku hlm 37-39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=46) (Tabel 3.5 [buku hlm 38-39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=47)), 3.3.1 [buku hlm 31-32](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=40) (Tabel 3.3), 3.3.3.1 [buku hlm 33-34](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=42), Bab II 2.2.2.1 [buku hlm 14-16](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=23), Persamaan 1 [buku hlm 15](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=24), Persamaan 2 [buku hlm 17](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=26), Persamaan 5 [buku hlm 18-19](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=27), Persamaan 6-9 [buku hlm 19-20](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=28), Random Forest [buku hlm 13-14](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=22), Tabel 3.1 [buku hlm 29](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=38), Tabel 3.4 [buku hlm 35-36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=44), Tabel L1.1 [buku hlm 72](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=81), Tabel 4.1 [buku hlm 47](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=56), Tabel 4.2 [buku hlm 48](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=57), Tabel 4.10 [buku hlm 59](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=68).

**Kode:** [landmark_pipeline.py](../../client_pipeline/webapp/backend/landmark_pipeline.py), [joint_angles.py](../../src/features/joint_angles.py), [window_scaler.py](../../src/features/window_scaler.py), [train_model.py](../../src/training/train_model.py), [app.py](../../client_pipeline/webapp/app.py).

Bagian ini sebagian besar mengulang tahap offline (sudut = A3, normalisasi = A5, window = A6, koordinat relatif = A7, Random Forest = A8). Yang benar-benar baru di live: buffer 15 pesan terakhir yang bergeser tiap pesan (stride 1), window boleh melintasi pergantian fase, hitung mundur, normalisasi per window di dalam Pipeline, dan keyakinan dengan ambang nol.

### Peta buku → kode (sesuai buku)

| # | Kalimat buku (hlm) | Kode | Cocok? |
|---|---|---|---|
| 1 | "Pada sisi server, data tersebut digunakan untuk menghitung joint angle dan disimpan sementara dalam buffer untuk membentuk sliding window sebanyak 15 frame." ([buku hlm 37](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=46)) | sudut [landmark_pipeline.py:141-156](../../client_pipeline/webapp/backend/landmark_pipeline.py#L141-L156), buffer [:130-131](../../client_pipeline/webapp/backend/landmark_pipeline.py#L130-L131) dan [:165-170](../../client_pipeline/webapp/backend/landmark_pipeline.py#L165-L170) | sama |
| 2 | "Setelah buffer berisi 15 frame, sistem membentuk 363 fitur menggunakan proses yang sama seperti pada tahap pelatihan model." ([buku hlm 37](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=46)) | [landmark_pipeline.py:172-173](../../client_pipeline/webapp/backend/landmark_pipeline.py#L172-L173), [:202-216](../../client_pipeline/webapp/backend/landmark_pipeline.py#L202-L216) | sama; pemeriksaan 777 window (hitungan tambahan) di Angka nyata |
| 3 | "sistem memeriksa apakah seluruh fitur pada window tersebut valid. Apabila terdapat fitur yang tidak valid, window tersebut tidak digunakan untuk melakukan prediksi." ([buku hlm 37](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=46)) | [landmark_pipeline.py:218-221](../../client_pipeline/webapp/backend/landmark_pipeline.py#L218-L221) | sama |
| 4 | "Jika seluruh fitur valid, model Random Forest menghasilkan satu dari enam kelas pada setiap jenis latihan berdasarkan tiga kondisi postur dan dua fase gerakan." ([buku hlm 37-38](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=46)) | [landmark_pipeline.py:223-232](../../client_pipeline/webapp/backend/landmark_pipeline.py#L223-L232), model [landmark_pipeline.py:104-107](../../client_pipeline/webapp/backend/landmark_pipeline.py#L104-L107) | sama |
| 5 | "Fase konsentrik dan eksentrik tetap digunakan pada proses klasifikasi, kemudian hasil klasifikasi setiap window diteruskan ke modul evaluasi siklus" ([buku hlm 38](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=47)) | [landmark_pipeline.py:178](../../client_pipeline/webapp/backend/landmark_pipeline.py#L178) | sama |
| 6 | "Model Random Forest disimpan terpisah untuk setiap latihan ... Scaler pada setiap model digunakan kembali saat aplikasi dijalankan agar normalisasi mengikuti parameter training." ([buku hlm 32](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=41)) | [train_model.py:91-97](../../src/training/train_model.py#L91-L97), [:130](../../src/training/train_model.py#L130), [window_scaler.py:54-66](../../src/features/window_scaler.py#L54-L66) | sama |
| 7 | Tabel 3.5: Ambang confidence, nilai "Tidak digunakan" ([buku hlm 39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=48)) | [landmark_pipeline.py:98](../../client_pipeline/webapp/backend/landmark_pipeline.py#L98), [:230-231](../../client_pipeline/webapp/backend/landmark_pipeline.py#L230-L231) | sama |
| 8 | Tabel 3.5: Data tidak valid, perlakuan "Window tidak diprediksi" ([buku hlm 39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=48)) | [landmark_pipeline.py:218-221](../../client_pipeline/webapp/backend/landmark_pipeline.py#L218-L221) | sama |
| 9 | Tabel 3.4 dan 3.5: window 0,5 detik, 15 frame, stride 1, fitur 165 + 132 + 66 = 363 ([buku hlm 35-36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=44), 38-39) | [landmark_pipeline.py:130-131](../../client_pipeline/webapp/backend/landmark_pipeline.py#L130-L131), [:203-216](../../client_pipeline/webapp/backend/landmark_pipeline.py#L203-L216) | sama |

Yang dikerjakan kode tetapi **tidak ada di buku (fakta kode)**: frame selama hitung mundur tidak masuk buffer, rata-rata koordinat melewati nilai kosong, nilai di luar min-max tidak dipotong, dan berkas model dibaca ulang tiap sesi.

### Pertanyaan pembuka

**Dosen:** "Bagaimana server mengubah 33 titik dari browser menjadi satu kelas postur?"

> **Lisan:** Server menghitung 11 sudut sendi dari titik itu. Sudut dan koordinat tiap frame disimpan di buffer yang menampung 15 frame terakhir. Begitu buffer penuh sistem menyusun 363 fitur lalu memeriksa apakah semuanya terisi. Kalau ada yang kosong window itu tidak diprediksi. Kalau semuanya terisi sudutnya diubah ke skala 0 sampai 1 dengan angka min dan max dari data pelatihan. Lalu Random Forest milik latihan itu memberi nilai untuk enam kelas dan kelas tertinggi menjadi hasil window. Nilai tertingginya dicatat sebagai keyakinan.

### Alur (mengikuti kotak Gambar 3.3)

1. **Model dimuat saat sesi dimulai** ([landmark_pipeline.py:104-113](../../client_pipeline/webapp/backend/landmark_pipeline.py#L104-L113), [app.py:50-57](../../client_pipeline/webapp/app.py#L50-L57)). Saat browser mengirim `init`, server membuka `<latihan>_rf.pkl` (Random Forest dan scaler dalam satu berkas) dan `<latihan>_feature_config.json` (nama 363 kolom, window 0,5 detik, visibility 0,6). Satu sesi berarti satu latihan dan satu model.
2. **Pesan masuk.** Pesan `landmarks` diteruskan ke `process_landmarks` ([app.py:59-66](../../client_pipeline/webapp/app.py#L59-L66), [landmark_pipeline.py:133](../../client_pipeline/webapp/backend/landmark_pipeline.py#L133)).
3. **Cek hitung mundur** ([:134-137](../../client_pipeline/webapp/backend/landmark_pipeline.py#L134-L137)). Selama hitung mundur (bawaan 5 detik) frame tidak masuk buffer.
4. **Hitung Joint Angle pada Server** ([:141-156](../../client_pipeline/webapp/backend/landmark_pipeline.py#L141-L156)). 33 titik disusun menjadi satu baris, dan baris itu kosong bila tidak ada orang. Dari baris itu dihitung 11 sudut, plus sudut utama untuk B3 dan B4.
5. **Simpan Data ke Buffer Sliding Window** ([:165-170](../../client_pipeline/webapp/backend/landmark_pipeline.py#L165-L170)). 11 sudut dan 132 nilai koordinat (33 titik × x, y, z, visibility) masuk antrean 15 frame.
6. **15 Frame Terkumpul?** ([:172-173](../../client_pipeline/webapp/backend/landmark_pipeline.py#L172-L173)). Belum → tunggu pesan berikutnya. Sudah → lanjut.
7. **Pembentukan 363 Fitur** ([:202-216](../../client_pipeline/webapp/backend/landmark_pipeline.py#L202-L216)).
8. **363 Fitur Valid?** ([:218-221](../../client_pipeline/webapp/backend/landmark_pipeline.py#L218-L221)). Ada yang kosong → **Window Tidak Diprediksi**, lalu pesan berikutnya. Semua terisi → lanjut.
9. **Normalisasi Min-Max di dalam model** ([window_scaler.py:54-66](../../src/features/window_scaler.py#L54-L66)). 165 kolom sudut menjadi skala 0 sampai 1, dan 198 kolom koordinat tidak diubah.
10. **Random Forest memberi nilai untuk 6 kelas** (`predict_proba`, [landmark_pipeline.py:225](../../client_pipeline/webapp/backend/landmark_pipeline.py#L225)).
11. **Hasil Klasifikasi** ([:226-232](../../client_pipeline/webapp/backend/landmark_pipeline.py#L226-L232)): kelas bernilai tertinggi, ditambah nilainya sebagai keyakinan.
12. **Diteruskan:** kelas window disimpan bersama sudut utama untuk evaluasi siklus ([:178](../../client_pipeline/webapp/backend/landmark_pipeline.py#L178), dibahas di B4). Kelas dan keyakinan juga ikut dalam balasan `result` ke browser. Browser memakainya untuk memilih foto bukti, sedangkan vonis yang tampil di layar adalah per siklus ([index.html:635-669](../../client_pipeline/webapp/frontend/index.html#L635-L669)).

Fungsi yang sama juga menghitung repetisi dan siklus ([:163](../../client_pipeline/webapp/backend/landmark_pipeline.py#L163), [:177-191](../../client_pipeline/webapp/backend/landmark_pipeline.py#L177-L191)). Itu bukan kotak B2 dan dibahas di B3 dan B4.

### Masuk dan keluar (contoh nyata)

Contoh: `squat_correct_p1_left45`, frame 99 dan window frame 85–99. Titiknya dari berkas CSV video yang sama (hasil MediaPipe Python), karena kiriman browser asli tidak tersimpan.

| | Isi |
|---|---|
| **Masuk (frame 99)** | 33 titik [x, y, z, v]. Bahu kiri (0,6474; 0,5681), pinggul kiri (0,5754; 0,6814), lutut kiri (0,7004; 0,7488; v 0,987), pergelangan kiri (0,6135; 0,8050; v 0,962), tumit kiri (0,5757; 0,8139; v 0,927) |
| **11 sudut frame 99** | leher 94,7; siku kiri 146,8, kanan 110,0; bahu kiri 118,2, kanan 73,8; pinggul kiri 85,9, kanan 173,3; lutut kiri 61,2, kanan 143,4; pergelangan kaki kiri 160,3, kanan 133,2. Sudut utama squat (rata-rata lutut kiri dan kanan) 102,3 |
| **Buffer** | Pesan 1 sampai 14: isi 1/15 sampai 14/15, belum ada kelas. Pesan 15: isi 15/15, kelas pertama muncul. Sesudah itu setiap pesan menghasilkan kelas baru |
| **363 fitur (window frame 85–99)** | Tabel 1 × 363, tanpa nilai kosong. Sudut lutut kiri: frame 85 = 91,0 (`left_knee_angle_f0`), frame 92 = 70,8 (`_f7`), frame 99 = 61,2 (`_f14`). Sudut frame 99 menjadi kolom `_f14`. Rata-rata lutut kiri: x 0,6937; y 0,7442; v 0,9878. Relatif lutut kiri: x 1,3526; y 0,5579 |
| **Keluar** | Tabel fitur diteruskan ke model → `squat_correct_eccentric`, keyakinan 0,974 (dibahas di B3). Label manual frame 85–99 di CSV juga eksentrik. Satu contoh bukan bukti akurasi |

Catatan: lutut kiri 61,2 dan kanan 143,4 berbeda jauh. Kamera ada di sisi kiri, jadi tungkai kanan lebih jauh dan kemungkinan sebagian tertutup tubuh. Itu dugaan, penyebab pastinya belum kami selidiki.

**Dari 363 fitur ke kelas (window yang sama):**

Contoh: window frame 85–99 dari `squat_correct_p1_left45`, sama dengan contoh di atas.

| | Isi |
|---|---|
| **Masuk** | Tabel 1 × 363 dari langkah 8. Sudut lutut kiri frame 85, 92, 99 = 91,0; 70,8; 61,2 derajat. Sudut leher frame 99 = 94,7 |
| **Normalisasi** | Lutut kiri memakai min 39,22 dan max 180,00 dari data latih. Nilai 91,0 menjadi 0,368; 70,8 menjadi 0,224; 61,2 menjadi 0,156. Leher frame 99: 94,7 menjadi 0,839. Koordinat tidak berubah (rata-rata lutut kiri x tetap 0,6937) |
| **Random Forest** | Nilai 6 kelas: eksentrik benar 0,974; konsentrik benar 0,018; backbend eksentrik 0,008; tiga kelas lain 0,000. Sebanyak 97 dari 100 pohon memilih kelas pertama |
| **Keluar** | `squat_correct_eccentric`, keyakinan 0,974. Balasan ke browser: `{"primary_angle": 102.3, "predicted_class": "squat_correct_eccentric", "confidence": 0.974, "rep_count": 0, "countdown_remaining": null, "cycle_result": null}` |

Label manual frame 85–99 di CSV juga eksentrik. Satu contoh bukan bukti akurasi.

### Kode inti 1: sudut per frame

([joint_angles.py:120-128](../../src/features/joint_angles.py#L120-L128), dipanggil di [landmark_pipeline.py:154](../../client_pipeline/webapp/backend/landmark_pipeline.py#L154))

**Tujuan:** mengubah 33 titik menjadi 11 sudut sendi di setiap frame. Sudut ini menjadi 165 dari 363 fitur klasifikasi dan juga bahan penghitung repetisi di B3. Sudut sengaja dikosongkan bila titiknya kurang jelas terlihat, supaya data yang meragukan tidak ikut menentukan hasil.

```python
# sepuluh sudut sendi: dihitung bila ketiga titiknya visibility >= 0,6
for angle_name, (a_name, b_name, c_name) in JOINT_ANGLE_TRIPLES.items():
    triple_ok = all(landmark_visibility(row, n) >= visibility_threshold
                     for n in (a_name, b_name, c_name))
    angles[angle_name] = (
        calculate_angle(landmark_point(row, a_name, use_z), landmark_point(row, b_name, use_z),
                         landmark_point(row, c_name, use_z))
        if triple_ok else np.nan
    )
```

**Urutan baca:**
1. Tiap sudut punya tiga titik (A, B, C) dan B adalah titik sudutnya. Daftarnya ada di `JOINT_ANGLE_TRIPLES` ([joint_angles.py:20-31](../../src/features/joint_angles.py#L20-L31)) dan Tabel L1.1.
2. `triple_ok`: ketiga titik harus punya visibility minimal 0,6.
3. Bila ya, sudut dihitung dari x dan y (Persamaan 1). Koordinat z tidak ikut karena `use_z` bernilai false.
4. Bila tidak, nilainya `np.nan`, artinya kosong.
5. Sudut leher dikerjakan terpisah ([:130-141](../../src/features/joint_angles.py#L130-L141)): rata-rata sisi kiri dan kanan, dan satu sisi cukup.

### Kode inti 2: buffer 15 frame

([landmark_pipeline.py:130-131](../../client_pipeline/webapp/backend/landmark_pipeline.py#L130-L131), [:170-175](../../client_pipeline/webapp/backend/landmark_pipeline.py#L170-L175))

**Tujuan:** mengumpulkan 15 frame terakhir (0,5 detik) menjadi satu potongan gerakan yang akan dinilai. Frame baru mendorong frame tertua keluar, jadi hasil klasifikasi diperbarui di setiap pesan sesudah pesan ke-15.

```python
self._swl = max(1, round(fps * self.window_sec))
self._buffer = deque(maxlen=self._swl)
...
self._buffer.append(frame_features)

# buffer penuh: bentuk 363 fitur lalu prediksi
if len(self._buffer) == self._swl:
    predicted_class = self._predict_from_buffer()
    confidence = self._last_confidence
```

**Urutan baca:**
1. `fps` selalu 30 dari browser (B1.17) dan `window_sec` 0,5 dari berkas konfigurasi model, jadi ukurannya 15 (Persamaan 2).
2. `deque(maxlen=15)` adalah antrean yang otomatis membuang yang tertua saat penuh.
3. Tiap pesan (di luar hitung mundur) menambah satu frame berisi 11 sudut dan 132 nilai koordinat.
4. Selama isinya kurang dari 15 tidak ada prediksi.
5. Saat isinya 15, `_predict_from_buffer` jalan. Antrean tetap 15 sesudahnya, jadi ini terjadi di setiap pesan berikutnya. Itulah stride 1.

### Kode inti 3: membentuk 363 fitur

([landmark_pipeline.py:202-216](../../client_pipeline/webapp/backend/landmark_pipeline.py#L202-L216))

**Tujuan:** menyusun satu window menjadi satu baris 363 fitur dengan bentuk yang sama persis seperti baris saat pelatihan, supaya model bisa membacanya. Isinya tiga kelompok: pola 11 sudut selama 15 frame (gerakan), posisi rata-rata tiap titik, dan posisi tiap titik relatif terhadap pinggul.

```python
def _predict_from_buffer(self):
    window_row = {}
    # 165 fitur: 11 sudut x 15 frame
    for f, frame_feat in enumerate(self._buffer):
        for col in ANGLE_COLUMNS:
            window_row[f"{col}_f{f}"] = frame_feat[col]
    # 132 fitur: rata-rata koordinat tiap landmark
    for name in POSE_LANDMARK_NAMES:
        for axis in ("x", "y", "z", "v"):
            col = f"{name}_{axis}"
            values = [frame_feat[col] for frame_feat in self._buffer]
            valid = [v for v in values if v == v]
            window_row[f"coord_mean_{col}"] = (sum(valid) / len(valid)) if valid else float("nan")
    # 66 fitur: koordinat relatif (Persamaan 6-9)
    window_row.update(compute_relative_coordinates(window_row))
```

**Urutan baca:**
1. `window_row` adalah kamus kosong yang akan berisi 363 nilai.
2. Blok 1 (165): untuk tiap dari 15 frame, ambil 11 sudutnya dan beri nama `_f0` sampai `_f14`. Urutan waktu terjaga.
3. Blok 2 (132): untuk tiap titik dan tiap nilai (x, y, z, visibility), ambil rata-rata 15 frame. Nilai kosong dilewati, dan hasilnya kosong hanya bila semua 15 nilai kosong.
4. Blok 3 (66): rata-rata x dan y tiap titik diubah menjadi posisi relatif terhadap tengah pinggul dengan skala panjang torso ([joint_angles.py:59-74](../../src/features/joint_angles.py#L59-L74), Persamaan 6–9).
5. Total 165 + 132 + 66 = 363.

### Kode inti 4: cek valid

([landmark_pipeline.py:218-221](../../client_pipeline/webapp/backend/landmark_pipeline.py#L218-L221))

**Tujuan:** memastikan hanya window yang lengkap yang dinilai model. Window yang berlubang dibuang daripada ditebak.

```python
# ada nilai kosong: window tidak diprediksi
if any(v != v for v in window_row.values()):
    self._last_confidence = None
    return None
```

**Urutan baca:**
1. `v != v` adalah cara memeriksa "kosong", karena nilai kosong (NaN) tidak sama dengan dirinya sendiri.
2. `any(...)`: cukup satu dari 363 nilai yang kosong.
3. Bila kosong, hasilnya `None` (tanpa kelas) dan sistem lanjut ke pesan berikutnya. Itulah kotak "Window Tidak Diprediksi".
4. Penyebab paling umum: satu sudut di salah satu dari 15 frame kosong (titik visibility di bawah 0,6), atau ada frame tanpa orang.

### Kode inti 5: normalisasi di dalam model

([window_scaler.py:53-66](../../src/features/window_scaler.py#L53-L66))

**Tujuan (untuk proyek ini):** menyamakan skala 11 sudut pada window live dengan skala saat pelatihan, supaya model menerima angka dalam bentuk yang sama dengan yang dipelajarinya. Angka min dan max sudah tersimpan di dalam model ([buku hlm 32](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=41)), jadi aplikasi tidak menghitung ulang dari data baru. Koordinat tidak disentuh.

```python
# dipakai saat live: per window setelah 363 fitur terbentuk
def transform(self, X):
    was_df = isinstance(X, pd.DataFrame)
    X = pd.DataFrame(X).copy()

    for base, cols in self.angle_cols_by_base_.items():
        if base not in self.angle_min_:
            continue
        lo, hi = self.angle_min_[base], self.angle_max_[base]
        span = hi - lo
        # Persamaan 5: (nilai - min) / (max - min)
        X[cols] = 0.0 if span == 0 else (X[cols] - lo) / span

    return X if was_df else X.to_numpy()
```

**Urutan baca:**
1. `angle_cols_by_base_` mengelompokkan 165 kolom sudut menurut nama sudut (11 kelompok × 15 frame).
2. `angle_min_` dan `angle_max_` adalah sudut terkecil dan terbesar dari frame data latih, tiap sudut punya sendiri.
3. `span = hi - lo` adalah selisihnya.
4. Baris `X[cols] = ...` menerapkan Persamaan 5 ke 15 kolom sudut itu sekaligus. Bila selisihnya nol hasilnya 0,0.
5. Nilai di luar min dan max tidak dipotong, jadi bisa di bawah 0 atau di atas 1.
6. Hasilnya tabel yang sama (363 kolom) dan diteruskan ke Random Forest.

### Kode inti 6: prediksi dan hasil

([landmark_pipeline.py:223-232](../../client_pipeline/webapp/backend/landmark_pipeline.py#L223-L232))

**Tujuan:** mengubah satu baris 363 fitur menjadi satu kelas postur untuk window itu, lengkap dengan seberapa yakin model. Kelas ini menjadi bahan evaluasi siklus di B4, dan keyakinannya dipakai browser untuk memilih foto bukti terbaik.

```python
# scaler lalu Random Forest dijalankan di dalam model
X = pd.DataFrame([{c: window_row[c] for c in self.feat_cols}], columns=self.feat_cols)
proba = self.pipeline.predict_proba(X)[0]
rf_step = self.pipeline.named_steps["rf"]
best_idx = proba.argmax()
confidence = float(proba[best_idx])
self._last_confidence = confidence
if confidence < self.class_confidence_threshold:
    return None
return rf_step.classes_[best_idx]
```

**Urutan baca:**
1. `X = pd.DataFrame(...)` menyusun 363 nilai dengan urutan kolom yang sama seperti saat pelatihan (`feat_cols` dari berkas konfigurasi).
2. `self.pipeline.predict_proba(X)` adalah satu panggilan yang menjalankan scaler lalu Random Forest. Hasilnya 6 angka (satu per kelas) yang jumlahnya 1.
3. `proba.argmax()` adalah nomor kelas dengan angka tertinggi.
4. `confidence` adalah angka tertinggi itu sendiri (pada contoh 0,974).
5. `class_confidence_threshold` bernilai 0,0 sehingga tidak pernah menolak. Tabel 3.5 menulis ambang confidence tidak digunakan.
6. `rf_step.classes_[best_idx]` memberi nama kelasnya, misalnya `squat_correct_eccentric`.

### Kode inti 7: model dan scaler jadi satu berkas

([train_model.py:91-97](../../src/training/train_model.py#L91-L97) dan [:130](../../src/training/train_model.py#L130))

**Tujuan:** memastikan aplikasi memakai min dan max yang berpasangan dengan Random Forest yang sama seperti saat pelatihan, karena keduanya disimpan dalam satu berkas.

```python
model = RandomForestClassifier(
    n_estimators=args.n_estimators,
    min_samples_leaf=args.min_samples_leaf,
    class_weight="balanced",
    random_state=args.random_state,
)
model.fit(X_train, y_train)
...
pipeline = Pipeline([("scaler", scaler), ("rf", model)])
```

**Urutan baca:**
1. `RandomForestClassifier(...)` membuat 100 pohon dengan `min_samples_leaf` 4, bobot kelas seimbang, dan seed 42. Nilainya masuk lewat opsi perintah (README). Yang tersimpan di model: 100, 4, balanced, 42.
2. `model.fit(...)` melatih pohon-pohon itu dengan data latih.
3. `Pipeline([("scaler", ...), ("rf", ...)])` merangkai dua langkah berurutan. Satu panggilan `predict_proba` menjalankan keduanya.

### Tabel parameter

**Dari Tabel 3.4 dan 3.5 ([buku hlm 35–36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=44), 38–39):**

| Parameter | Nilai buku | Baris kode |
|---|---|---|
| Joint angle | 11 sudut | [joint_angles.py:38](../../src/features/joint_angles.py#L38), [landmark_pipeline.py:154](../../client_pipeline/webapp/backend/landmark_pipeline.py#L154) |
| Visibility minimum | 0,6 | [joint_angles.py:17](../../src/features/joint_angles.py#L17), `visibility_threshold` di konfigurasi model |
| Durasi window | 0,5 detik | `window_sec` di konfigurasi model, [landmark_pipeline.py:111](../../client_pipeline/webapp/backend/landmark_pipeline.py#L111) |
| Jumlah frame | 15 frame | [landmark_pipeline.py:130](../../client_pipeline/webapp/backend/landmark_pipeline.py#L130) (Persamaan 2) |
| Stride | 1 frame | [landmark_pipeline.py:131](../../client_pipeline/webapp/backend/landmark_pipeline.py#L131), [:172-173](../../client_pipeline/webapp/backend/landmark_pipeline.py#L172-L173) |
| Fitur sudut | 165 | [landmark_pipeline.py:204-207](../../client_pipeline/webapp/backend/landmark_pipeline.py#L204-L207) |
| Fitur rata-rata landmark | 132 | [landmark_pipeline.py:208-214](../../client_pipeline/webapp/backend/landmark_pipeline.py#L208-L214) |
| Fitur relatif | 66 | [landmark_pipeline.py:215-216](../../client_pipeline/webapp/backend/landmark_pipeline.py#L215-L216) |
| Total fitur | 363 | `feat_cols` di konfigurasi model (363 nama kolom) |
| Data tidak valid | Window tidak diprediksi | [landmark_pipeline.py:218-221](../../client_pipeline/webapp/backend/landmark_pipeline.py#L218-L221) |

**Yang tidak ada di Tabel 3.4 atau 3.5 (jawab sebagai fakta kode):**
- Sudut hanya memakai x dan y. Alasannya ada di [buku hlm 14](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=23) (Arrowsmith et al. 2023: koordinat z lebih berisik).
- Sudut leher = rata-rata dua sisi, satu sisi cukup. Ini ada di Tabel L1.1 ([buku hlm 72](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=81)).
- Frame selama hitung mundur tidak masuk buffer ([:137](../../client_pipeline/webapp/backend/landmark_pipeline.py#L137), [:161](../../client_pipeline/webapp/backend/landmark_pipeline.py#L161)).
- Rata-rata koordinat melewati nilai kosong ([:213](../../client_pipeline/webapp/backend/landmark_pipeline.py#L213)).

**Dari Tabel 3.3, 3.4, dan 3.5 ([buku hlm 31–32](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=40), 36, 38–39):**

| Parameter | Nilai buku | Baris kode |
|---|---|---|
| Normalisasi | Min-Max pada 11 sudut (Persamaan 5; teks [buku hlm 18–19](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=27) dan 33) | [window_scaler.py:54-66](../../src/features/window_scaler.py#L54-L66) (live), [:37-38](../../src/features/window_scaler.py#L37-L38) (latih) |
| Min dan max | dari data training | `angle_min_` dan `angle_max_` ([window_scaler.py:14-16](../../src/features/window_scaler.py#L14-L16)) |
| Model | Random Forest, satu per latihan | [landmark_pipeline.py:104-107](../../client_pipeline/webapp/backend/landmark_pipeline.py#L104-L107) |
| Jumlah pohon | 100 | [train_model.py:92](../../src/training/train_model.py#L92) |
| min_samples_leaf | 4 | [train_model.py:93](../../src/training/train_model.py#L93); nilai bawaan perintah **1** ([:71](../../src/training/train_model.py#L71)), produksi memakai `--min-samples-leaf 4` (README) dan nilai 4 tersimpan di model |
| class_weight | balanced | [train_model.py:94](../../src/training/train_model.py#L94) |
| random_state | 42 | [train_model.py:95](../../src/training/train_model.py#L95) |
| Jumlah kelas | 6 per latihan | `classes_` di model |
| Ambang confidence | Tidak digunakan | [landmark_pipeline.py:98](../../client_pipeline/webapp/backend/landmark_pipeline.py#L98), [:230-231](../../client_pipeline/webapp/backend/landmark_pipeline.py#L230-L231) |
| Data tidak valid | Window tidak diprediksi | [landmark_pipeline.py:218-221](../../client_pipeline/webapp/backend/landmark_pipeline.py#L218-L221) (B2) |

**Yang tidak ada di tabel (jawab sebagai fakta kode):**
- Nilai ambang 0,0 adalah bawaan, dan browser tidak mengirim nilai lain ([index.html:717](../../client_pipeline/webapp/frontend/index.html#L717)).
- Bila min sama dengan max hasilnya 0,0, dan nilai di luar min–max tidak dipotong.
- Berkas model dibaca ulang setiap sesi baru (tiap `init`).
- Di layar, akhiran fase dibuang: `squat_correct_eccentric` tampil sebagai `squat_correct` ([index.html:448-452](../../client_pipeline/webapp/frontend/index.html#L448-L452)).

### Angka nyata (hitungan tambahan memakai kode server resmi, bukan pengujian di buku)

| Angka | Nilai |
|---|---|
| Squat p1 benar kiri45 (467 frame) | 0 frame cacat; 453 window semuanya diprediksi |
| Bench p1 benar kiri45 (900 frame pertama) | 110 frame cacat (12,2%); 886 window; 776 diprediksi; 110 dibuang (12,4%) |
| Deadlift p1 benar kiri45 (900 frame pertama) | 143 frame cacat (15,9%); 886 window; 729 diprediksi; 157 dibuang (17,7%) |
| Satu frame cacat di tengah (squat, frame 200) | 15 dari 96 window dibuang, baik karena tumit kiri v = 0,3 maupun karena tanpa orang |
| Latih lawan live (pemeriksaan 16 Nov, 777 window) | kolom sudut selisih 0; koordinat selisih ≤ 1,1e-15; kelas sama 777 dari 777 |

"Frame cacat" artinya minimal satu dari 11 sudutnya kosong.

**Normalisasi dan prediksi (Random Forest):**

| Angka | Nilai |
|---|---|
| Berkas model | squat 6,1 MB; bench 5,0 MB; deadlift 7,4 MB |
| Kelas per model | 6 (3 postur × 2 fase), tiap model 100 pohon |
| Contoh keyakinan | 0,974 (97 dari 100 pohon sepakat) |
| Min dan max lutut kiri | 39,22 dan 180,00 derajat (sama dengan A5) |
| Hasil resmi A1 (Tabel 4.1 [buku hlm 47](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=56)) | F1 weighted: squat 0,8818; bench 0,9148; deadlift 0,9545; gabungan 0,9203 (7.432 window uji) |
| Orang di luar data pelatihan (Tabel 4.10 [buku hlm 59](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=68)) | ketepatan 62,3% (v1) dan 65,8% (v2) |

Waktu proses server dan pengaruh fitur model **tidak dibahas di berkas ini**. Pengaruh fitur ada di berkas pertanyaan sulit (C4).

### Tanya-jawab B2

| # Pertanyaan | Jawaban lisan | Bukti kode | Bukti buku |
|---|---|---|---|
| **B2.1** Apa itu joint angle dan kenapa dipakai? | Joint angle adalah besar sudut di satu sendi yang dibentuk tiga titik tubuh. Contohnya sudut lutut dibentuk oleh pinggul dan lutut serta pergelangan kaki. Sudut dihitung dari x dan y saja karena koordinat z lebih berisik menurut Arrowsmith et al. (2023). | [joint_angles.py:84-97](../../src/features/joint_angles.py#L84-L97); [landmark_pipeline.py:154](../../client_pipeline/webapp/backend/landmark_pipeline.py#L154) | [buku hlm 14](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=23) (Qi 2025, Hamilton 2024, alasan x dan y); [buku hlm 15](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=24) (Persamaan 1); [buku hlm 16](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=25) ("mengevaluasi hubungan antarsendi dalam menentukan kebenaran postur") |
| **B2.2** Sudut apa saja yang dihitung? | Ada 11 sudut. Leher satu. Bahu siku pinggul lutut dan pergelangan kaki masing-masing kiri dan kanan. Daftarnya mengacu pada Ko et al. (2024). | [joint_angles.py:20-38](../../src/features/joint_angles.py#L20-L38) | [buku hlm 16](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=25); Tabel L1.1 [buku hlm 72](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=81); Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) |
| **B2.3** Kenapa ada sudut yang kosong? | Sudut hanya dihitung bila ketiga titiknya punya visibility minimal 0,6. Kalau salah satu titik kurang jelas terlihat sudutnya dikosongkan. | [joint_angles.py:120-128](../../src/features/joint_angles.py#L120-L128) | [buku hlm 33](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=42); Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) |
| **B2.4** Apa itu visibility dan kenapa 0,6? | Visibility adalah nilai dari MediaPipe untuk seberapa yakin sebuah titik terlihat jelas. Batas 0,6 tertulis di Tabel 3.4. Alasan memilih angka itu tidak ada di buku. | [joint_angles.py:17](../../src/features/joint_angles.py#L17), [:122](../../src/features/joint_angles.py#L122) | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45); alasan angka **tidak ada di buku** |
| **B2.5** Kenapa sudut leher dihitung beda? | Leher memakai dua tiga-titik yaitu sisi kiri dan sisi kanan lalu diambil rata-ratanya. Kalau hanya satu sisi terbaca sudut sisi itu yang dipakai. | [joint_angles.py:130-141](../../src/features/joint_angles.py#L130-L141) | Tabel L1.1 [buku hlm 72](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=81) |
| **B2.6** Apa itu buffer dan kenapa 15 frame? | Buffer adalah tempat penampungan sementara untuk 15 frame terakhir. Lima belas frame sama dengan 0,5 detik pada 30 frame per detik. Buku menyebut 0,5 detik dipertahankan sebagai kompromi antara kecepatan respons dan jumlah sampel. | [landmark_pipeline.py:130-131](../../client_pipeline/webapp/backend/landmark_pipeline.py#L130-L131) | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45); Persamaan 2 [buku hlm 17](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=26); [buku hlm 55](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=64) ("kompromi") |
| **B2.7** Kenapa tidak 0,8 detik yang F1-nya lebih tinggi? | Hasil itu hanya pada pembagian data 70:30 dan jumlah sampelnya ikut berubah. Seluruh pengujian real-time memakai 15 frame. Window yang lebih panjang kami tulis sebagai pengembangan selanjutnya. | `window_sec` di konfigurasi model | Tabel 4.6 [buku hlm 55](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=64); [buku hlm 56](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=65) dan [buku hlm 69](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=78) (saran pengembangan) |
| **B2.8** Apa itu sliding window dan stride 1? | Sliding window adalah potongan 15 frame yang digeser. Stride 1 artinya digeser satu frame tiap kali. Jadi setiap frame baru membentuk window baru. | [landmark_pipeline.py:131](../../client_pipeline/webapp/backend/landmark_pipeline.py#L131), [:170-175](../../client_pipeline/webapp/backend/landmark_pipeline.py#L170-L175) | [buku hlm 17](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=26) (digeser satu frame); [buku hlm 34](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=43); Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45); [buku hlm 52](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=61) ("14 dari 15 frame yang sama") |
| **B2.9** Kenapa model menilai window dan bukan satu frame? | Window menggabungkan 15 frame berurutan sebagai satu sampel supaya pola gerakan dalam waktu ikut menjadi masukan. Buku membandingkan window dengan per-frame di Tabel 4.3 dan menyatakan penyebab selisih F1 belum dapat dipastikan. | [landmark_pipeline.py:172-175](../../client_pipeline/webapp/backend/landmark_pipeline.py#L172-L175) | [buku hlm 16](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=25) ("memanfaatkan informasi temporal"); [buku hlm 52](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=61) (Tabel 4.3) |
| **B2.10** Apa isi 363 fitur? | Ada tiga kelompok. Sebanyak 165 fitur adalah 11 sudut dari 15 frame. Sebanyak 132 fitur adalah rata-rata posisi 33 titik. Sebanyak 66 fitur adalah posisi relatif terhadap pinggul. | [landmark_pipeline.py:203-216](../../client_pipeline/webapp/backend/landmark_pipeline.py#L203-L216) | [buku hlm 34](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=43); Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45); Tabel 3.5 [buku hlm 38–39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=47) |
| **B2.11** Kenapa koordinat dirata-ratakan per window? | Supaya setiap titik punya satu nilai yang mewakili posisinya selama satu window. | [landmark_pipeline.py:208-214](../../client_pipeline/webapp/backend/landmark_pipeline.py#L208-L214) | [buku hlm 34](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=43) (kutipan hampir persis) |
| **B2.12** Apa itu koordinat relatif dan buat apa? | Posisi tiap titik dihitung terhadap tengah pinggul lalu dibagi panjang torso. Tujuannya mengurangi pengaruh posisi tubuh di frame dan ukuran tubuh dan jarak ke kamera. Pilihan pinggul mengikuti Lee et al. (2026). | [joint_angles.py:59-74](../../src/features/joint_angles.py#L59-L74); [landmark_pipeline.py:216](../../client_pipeline/webapp/backend/landmark_pipeline.py#L216) | [buku hlm 19–20](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=28) (Persamaan 6–9); alasan memilih pinggul selain mengikuti Lee **tidak ada di buku** |
| **B2.13** Kenapa koordinat relatif dari rata-rata window dan bukan per frame? | Buku menulis bahwa relative coordinate dihitung pada x dan y yang sudah dirangkum dalam window. Alasan memilih cara itu tidak tertulis. | [landmark_pipeline.py:215-216](../../client_pipeline/webapp/backend/landmark_pipeline.py#L215-L216) | [buku hlm 34](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=43) ("bukan pada setiap frame"); [buku hlm 20](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=29); alasan **tidak ada di buku** |
| **B2.14** Apakah fitur live sama dengan saat pelatihan? | Buku menulis prosesnya sama dengan tahap pelatihan. Pemeriksaan tambahan pada 777 window dari tiga video memberi kolom sudut selisih nol dan kelas sama semuanya. Pemeriksaan itu belum mencakup beda YOLO dan MediaPipe di browser. | [landmark_pipeline.py:202-216](../../client_pipeline/webapp/backend/landmark_pipeline.py#L202-L216) lawan [sliding_window.py:80](../../src/features/sliding_window.py#L80) (`build_windows_from_runs`) | [buku hlm 37](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=46) ("proses yang sama seperti pada tahap pelatihan"); pemeriksaan 777 window **tidak ada di buku** |
| **B2.15** Apa yang terjadi bila ada fitur kosong? | Window itu tidak diprediksi dan sistem menunggu frame berikutnya. Tidak ada tebakan untuk window itu. | [landmark_pipeline.py:218-221](../../client_pipeline/webapp/backend/landmark_pipeline.py#L218-L221) | [buku hlm 37](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=46); Tabel 3.5 [buku hlm 39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=48); [buku hlm 52](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=61) |
| **B2.16** Kenapa satu frame buruk membatalkan banyak window? | Setiap frame ikut berada di 15 window berurutan. Jadi satu frame dengan sudut kosong membuat 15 window gagal. Pada uji kami satu frame cacat membatalkan 15 dari 96 window. | [landmark_pipeline.py:131](../../client_pipeline/webapp/backend/landmark_pipeline.py#L131), [:219](../../client_pipeline/webapp/backend/landmark_pipeline.py#L219) | [buku hlm 52](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=61) ("14 dari 15 frame yang sama"; "window dengan fitur sudut tidak valid ... tidak menghasilkan prediksi"); angka 15 dari 96 **tidak ada di buku** |
| **B2.17** Kenapa di layar kadang muncul "Belum cukup data"? | Siklus butuh minimal 3 window yang terprediksi dan rentang sudut yang cukup. Kalau banyak window dibuang karena titik kurang jelas terlihat siklus itu dinilai belum cukup data. | [landmark_pipeline.py:29](../../client_pipeline/webapp/backend/landmark_pipeline.py#L29), [:44-50](../../client_pipeline/webapp/backend/landmark_pipeline.py#L44-L50) | [buku hlm 42–43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=51) (Tabel 3.7); [buku hlm 66–67](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=75) (kelas X); tulisan Belum cukup data **tidak ada di buku** (teks layar) |
| **B2.18** Apa yang terjadi selama hitung mundur? | Frame yang datang selama hitung mundur tidak dimasukkan ke buffer dan tidak dihitung. Lima detik adalah nilai bawaan yang bisa diubah di Pengaturan. | [landmark_pipeline.py:134-137](../../client_pipeline/webapp/backend/landmark_pipeline.py#L134-L137), [:161](../../client_pipeline/webapp/backend/landmark_pipeline.py#L161); [app.py:53](../../client_pipeline/webapp/app.py#L53) | [buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52) (hitung mundur di Pengaturan) |
| **B2.19** Bagaimana kalau tidak ada orang di frame? | Browser mengirim titik kosong. Server mengisi semua nilai dengan kosong sehingga sudutnya kosong dan 15 window berikutnya tidak diprediksi. | [landmark_pipeline.py:141-151](../../client_pipeline/webapp/backend/landmark_pipeline.py#L141-L151) | [buku hlm 37](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=46) (fitur tidak valid → tidak diprediksi) |
| **B2.20** Apakah model benar-benar mengandalkan sudut? | Sudut dirancang sebagai fitur utama dan koordinat sebagai pendukung. Pada model akhir pengaruh terbesar justru ada di koordinat. Karena itu kami tidak menyebut model berbasis sudut saja. | pengaruh fitur dari `feature_importances_` model (skrip tambahan; angkanya di berkas C4) | [buku hlm 14](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=23) ("fitur utama ... fitur pendukung"); angka pengaruh **tidak ada di buku** |
| **B2.21** Apa itu Random Forest dan bagaimana ia memutuskan? | Random Forest adalah kumpulan banyak pohon keputusan. Tiap pohon memberi suara berdasarkan fitur lalu suara digabung menjadi satu keputusan. Di sini ada 100 pohon. | [train_model.py:91-96](../../src/training/train_model.py#L91-L96) | [buku hlm 13](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=22) ("membangun sejumlah decision tree dan menggabungkan hasil prediksi"); Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) |
| **B2.22** Kenapa memakai Random Forest? | Penelitian rujukan Ko et al. (2024) menguji beberapa algoritma dan pada bench press Random Forest terbaik dengan F1 0,970. Kami memakai algoritma yang sama. Kami tidak menguji algoritma klasifikasi lain. | [train_model.py:91](../../src/training/train_model.py#L91) | [buku hlm 22–23](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=31) (Ko et al.); [buku hlm 13](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=22) (Farhani et al. 2022); pengujian algoritma lain **tidak ada di buku** |
| **B2.23** Kenapa satu model per latihan? | Setiap latihan punya gerakan dan kelas sendiri. Buku menulis model disimpan terpisah karena tiap latihan memakai model klasifikasi masing-masing. Pengguna memilih latihan lebih dulu sehingga server hanya memuat model itu. | [landmark_pipeline.py:104-107](../../client_pipeline/webapp/backend/landmark_pipeline.py#L104-L107); [app.py:50-55](../../client_pipeline/webapp/app.py#L50-L55) | [buku hlm 32](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=41); [buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39) dan 34 ("secara terpisah") |
| **B2.24** Apa saja enam kelas itu? | Enam kelas adalah tiga kondisi postur dikali dua fase gerakan. Pada squat kondisinya benar dan lutut masuk dan punggung melengkung ke belakang. Masing-masing ada saat naik dan saat turun. | `classes_` di model | Tabel 3.1 [buku hlm 29](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=38); [buku hlm 4](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=13) |
| **B2.25** Apa itu konsentrik dan eksentrik, dan kenapa jadi bagian kelas? | Konsentrik adalah fase naik dan eksentrik adalah fase turun. Buku menulis kedua fase tetap dipakai pada klasifikasi. Alasan khusus membaginya tidak tertulis di buku. Di layar hanya nama postur yang tampil. | [index.html:448-452](../../client_pipeline/webapp/frontend/index.html#L448-L452) | [buku hlm 4](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=13); [buku hlm 29](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=38); [buku hlm 38](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=47); alasan membagi fase **tidak ada di buku** |
| **B2.26** Apa itu keyakinan (confidence)? | Keyakinan adalah angka tertinggi dari enam nilai kelas. Angka itu kira-kira porsi suara 100 pohon untuk kelas yang terpilih. Pada contoh keyakinannya 0,974 dan 97 dari 100 pohon sepakat. | [landmark_pipeline.py:225-229](../../client_pipeline/webapp/backend/landmark_pipeline.py#L225-L229) | Tabel 3.5 [buku hlm 39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=48); arti keyakinan **tidak ada di buku** |
| **B2.27** Kenapa ambang confidence tidak dipakai? | Parameter ambang ada di kode tetapi nilainya nol sehingga tidak pernah menolak hasil. Buku menulis ambang confidence tidak digunakan. Alasannya tidak tertulis dan belum kami coba. Ambang bisa menjadi saran pengembangan. | [landmark_pipeline.py:98](../../client_pipeline/webapp/backend/landmark_pipeline.py#L98), [:230-231](../../client_pipeline/webapp/backend/landmark_pipeline.py#L230-L231); [app.py:54](../../client_pipeline/webapp/app.py#L54) | Tabel 3.5 [buku hlm 39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=48); alasan **tidak ada di buku** |
| **B2.28** Untuk apa keyakinan kalau ambangnya tidak dipakai? | Browser memakai keyakinan untuk memilih foto bukti pada ringkasan latihan. Foto diambil dari window yang kelasnya sama dengan kelas siklus dan sudutnya tidak di 30% teratas lalu dipilih yang keyakinannya paling tinggi. | [index.html:454-480](../../client_pipeline/webapp/frontend/index.html#L454-L480) | aturan pemilihan foto **tidak ada di buku** |
| **B2.29** Apa itu normalisasi Min-Max dan di mana dilakukan saat live? | Normalisasi mengubah tiap sudut ke skala 0 sampai 1 dengan min dan max dari data pelatihan. Saat live ia berjalan otomatis di dalam model sebelum Random Forest. Kode server tidak memanggilnya sendiri. | [window_scaler.py:54-66](../../src/features/window_scaler.py#L54-L66); [landmark_pipeline.py:225](../../client_pipeline/webapp/backend/landmark_pipeline.py#L225) | Persamaan 5 [buku hlm 18–19](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=27); [buku hlm 33](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=42); [buku hlm 32](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=41) ("Scaler ... digunakan kembali saat aplikasi dijalankan") |
| **B2.30** Kenapa hanya sudut yang dinormalisasi? | Buku menulis Min-Max dilakukan hanya pada joint angle. Koordinat dari MediaPipe sudah berskala sekitar 0 sampai 1. Alasan buku tidak menormalisasi koordinat tidak tertulis. | [window_scaler.py:1](../../src/features/window_scaler.py#L1) | [buku hlm 18–19](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=27) dan 33; skala koordinat MediaPipe dan alasannya **tidak ada di buku** |
| **B2.31** Bukankah Random Forest tidak peka skala? | Benar. Pohon keputusan pada dasarnya tidak peka skala. Normalisasi dipakai mengikuti Ko et al. dan alasan di buku. Dampaknya pada Random Forest tidak kami uji dan kami tidak mengklaim ia menaikkan akurasi. | [window_scaler.py:1](../../src/features/window_scaler.py#L1) | [buku hlm 18](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=27); efek pada RF **tidak ada di buku** (sama dengan A5.10) |
| **B2.32** Kenapa scaler ada di dalam berkas model dan apa itu Pipeline? | Scaler disimpan bersama Random Forest sebagai satu Pipeline. Dengan begitu aplikasi memakai min dan max yang sama dengan pelatihan. Pipeline adalah rangkaian langkah yang berjalan berurutan lewat satu panggilan. | [train_model.py:123-138](../../src/training/train_model.py#L123-L138) | Tabel 3.3 [buku hlm 31–32](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=40) ("Model Random Forest beserta scaler"); [buku hlm 32](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=41) |
| **B2.33** Apakah normalisasi live sama dengan saat pelatihan? | Rumus dan angkanya sama. Saat pelatihan normalisasi dikerjakan per frame sebelum window. Saat live dikerjakan per window setelah 363 fitur. Hasilnya sama karena rumus bekerja pada tiap angka. | [window_scaler.py:29-39](../../src/features/window_scaler.py#L29-L39) lawan [:54-66](../../src/features/window_scaler.py#L54-L66) | [buku hlm 19](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=28) ("min dan max ... juga digunakan untuk ... implementasi aplikasi"); perbedaan urutan **tidak ada di buku**; pemeriksaan 777 window (16 Nov) selisih nol |
| **B2.34** Bagaimana kalau gerakan di luar enam kelas? | Model hanya bisa memilih satu dari enam kelas yang dilatih. Kesalahan di luar kelas itu tidak dikenali sebagai kategori sendiri. | `classes_` di model | [buku hlm 4](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=13) dan 29; pernyataan eksplisit soal kesalahan lain **tidak ada di buku** |
| **B2.35** Seberapa akurat modelnya? | Pada pembagian 70:30 F1 weighted gabungan 0,9203. Peserta dan rekaman yang sama ada di pelatihan dan pengujian. Pada orang di luar data pelatihan ketepatan sistem 62,3% pada v1 dan 65,8% pada v2. | `*_evaluation.json` di folder model | Tabel 4.1 [buku hlm 47](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=56); [buku hlm 49](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=58); Tabel 4.10 [buku hlm 59](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=68); [buku hlm 65](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=74) |
| **B2.36** Kelas mana yang paling lemah? | Recall terendah ada pada lutut masuk eksentrik 0,590 dan tangan terlalu lebar eksentrik pada bench 0,719 dan punggung membulat eksentrik pada deadlift 0,813. F1 fase eksentrik lebih rendah dari konsentrik pada 8 dari 9 pasangan kelas. | `*_evaluation.json` | Tabel 4.2 [buku hlm 48](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=57) |
| **B2.37** Apa yang terjadi pada window yang tidak punya hasil? | Window tanpa hasil disimpan dengan kelas kosong. Ia tidak ikut suara terbanyak pada siklus. Siklus butuh minimal 3 window yang punya kelas. | [landmark_pipeline.py:178](../../client_pipeline/webapp/backend/landmark_pipeline.py#L178), [:42-45](../../client_pipeline/webapp/backend/landmark_pipeline.py#L42-L45) | [buku hlm 42–43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=51); [buku hlm 66–67](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=75) |
| **B2.38** Apakah model dilatih ulang saat aplikasi berjalan? | Tidak. Model sudah dilatih sebelumnya dan hanya dibaca dari berkas saat sesi dimulai. | [landmark_pipeline.py:104-107](../../client_pipeline/webapp/backend/landmark_pipeline.py#L104-L107) | [buku hlm 11](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=20) (model diintegrasikan ke aplikasi setelah pelatihan) |

### Peta cakupan B2

| Elemen | Pertanyaan |
|---|---|
| 11 sudut, daftar sudut, sudut leher, x dan y saja | B2.1, B2.2, B2.5 |
| Visibility dan sudut kosong | B2.3, B2.4 |
| Buffer, 15 frame, 0,5 detik | B2.6, B2.7 |
| Sliding window, stride, window lawan per-frame | B2.8, B2.9 |
| 363 fitur (sudut, rata-rata, relatif) | B2.10, B2.11, B2.12, B2.13, B2.20 |
| Fitur live lawan pelatihan | B2.14 |
| Cek valid, window dibuang, dampaknya | B2.15, B2.16, B2.17, B2.19 |
| Hitung mundur | B2.18 |
| Random Forest dan alasan memilihnya | B2.21, B2.22 |
| Satu model per latihan, berkas model, tidak dilatih ulang | B2.23, B2.32, B2.38 |
| Enam kelas dan fase | B2.24, B2.25, B2.34 |
| Keyakinan dan ambang | B2.26, B2.27, B2.28 |
| Normalisasi Min-Max | B2.29, B2.30, B2.31, B2.33 |
| Akurasi dan kelas lemah | B2.35, B2.36 |
| Window tanpa hasil | B2.37 |

### Catatan istilah

| Istilah | Arti |
|---|---|
| Joint angle | Besar sudut di satu sendi dari tiga titik tubuh. |
| Landmark | Satu titik tubuh dari MediaPipe. Ada 33. |
| Visibility | Nilai dari MediaPipe, 0 sampai 1, seberapa yakin titik itu terlihat jelas. |
| Kosong (NaN) | Nilai "tidak ada". Dipakai bila sudut tidak bisa dihitung. |
| Buffer | Tempat simpan sementara. Di sini antrean 15 frame terakhir. |
| `deque` | Antrean yang otomatis membuang yang tertua saat penuh. |
| Window | Potongan 15 frame berurutan yang dinilai sebagai satu sampel. |
| Sliding window dan stride | Window yang digeser. Stride 1 berarti digeser satu frame tiap kali. |
| Fitur | Satu angka yang dibaca model. Satu window punya 363. |
| Koordinat relatif | Posisi titik terhadap tengah pinggul, dibagi panjang torso. |
| Torso | Badan bagian tengah. Di sini jarak tengah bahu ke tengah pinggul. |
| Sudut utama | Satu sudut per latihan (lutut, siku, pinggul) untuk repetisi dan siklus (B3 dan B4). |
| Pengaruh fitur | Seberapa besar tiap fitur dipakai pohon-pohon model. |
| Random Forest | Kumpulan banyak pohon keputusan yang suaranya digabung. |
| Pohon keputusan | Rangkaian pertanyaan "fitur ini lebih besar dari angka ini?" sampai ke satu kelas. |
| Scaler | Bagian yang mengubah skala angka. Di sini Min-Max pada sudut. |
| Pipeline | Rangkaian langkah berurutan: scaler lalu Random Forest. |
| `predict_proba` | Memberi nilai tiap kelas (jumlahnya 1) dan bukan hanya satu jawaban. |
| Keyakinan (confidence) | Nilai tertinggi dari `predict_proba`. |
| `classes_` | Daftar enam nama kelas milik model. |
| `.pkl` | Berkas model yang sudah dilatih dan disimpan. |
| `feat_cols` | Daftar 363 nama kolom fitur dengan urutan tetap. |
| Konsentrik dan eksentrik | Fase naik dan fase turun dalam satu gerakan. |
| F1 weighted | Rata-rata F1 yang dibobot jumlah sampel tiap kelas (Persamaan 11). |

**Beda kecil lawan pelatihan** (jawab jujur bila ditanya):
- Normalisasi: saat pelatihan sebelum window, saat live di dalam model setelah 363 fitur (langkah 9 dan Kode inti 5). Hasilnya sama.
- Window live = 15 pesan terakhir tanpa tahu batas fase. Saat pelatihan window yang melintasi pergantian fase atau frame `excluded` tidak dibuat. Contoh: window frame 60-74 melintasi pergantian fase di frame 70 dan terbaca konsentrik dengan keyakinan 0,736. Siklus lalu memakai suara terbanyak dari banyak window (B4).
- Durasi nyata window ikut FPS (B1.16).

Efek tiap beda tidak diuji terpisah. Buktinya ujung ke ujung adalah pengujian orang baru.

## B3 Repetisi dan MAE

**Posisi:** 3.3.3.3 Modul Perhitungan Repetisi (Gambar 3.4). Kotak sesudahnya, evaluasi siklus, adalah B4.

**Buku:** 3.3.3.3 [buku hlm 39–41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=48) (Gambar 3.4 [buku hlm 40](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=49), Tabel 3.6 [buku hlm 41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50)), Bab II 2.2.2.3 [buku hlm 17–18](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=26) (Persamaan 4), Persamaan 12 [buku hlm 21](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=30), Tabel 4.7 [buku hlm 56](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=65), Tabel 4.9–4.10 [buku hlm 58–59](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=67), Tabel 4.13 [buku hlm 65](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=74), Lampiran 2 Kode L2.3 [buku hlm 74–75](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=83).

**Kode:** [rep_counter.py](../../src/app/rep_counter.py), [joint_angles.py](../../src/features/joint_angles.py), [landmark_pipeline.py](../../client_pipeline/webapp/backend/landmark_pipeline.py), [B1_repetisi.py](../../docs/pengujian/B1_repetisi/B1_repetisi.py).

### Peta buku → kode (sesuai buku)

| Kalimat buku (hlm) | Kode (file dan baris) |
|---|---|
| "berfungsi untuk menghitung jumlah repetisi berdasarkan perubahan joint angle ... berjalan terpisah dari klasifikasi Random Forest" ([buku hlm 39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=48)) | [landmark_pipeline.py:163](../../client_pipeline/webapp/backend/landmark_pipeline.py#L163): dipanggil sebelum buffer dan tidak memakai kelas |
| "Sudut lutut dipakai untuk squat. Sudut siku ... bench press. Sudut pinggul ... deadlift" ([buku hlm 39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=48)) | [joint_angles.py:76-81](../../src/features/joint_angles.py#L76-L81) |
| "Jika kedua sisi terdeteksi ... rata-rata ... Jika hanya satu sisi ... nilai dari sisi tersebut dipakai" ([buku hlm 39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=48)) | [joint_angles.py:153-175](../../src/features/joint_angles.py#L153-L175) |
| "dihaluskan dengan rata-rata bergerak sebanyak lima frame" ([buku hlm 39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=48)) | [rep_counter.py:59-63](../../src/app/rep_counter.py#L59-L63), [:77](../../src/app/rep_counter.py#L77) |
| "melacak arah perubahan sudut serta nilai ekstrem berupa puncak dan lembah" ([buku hlm 39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=48)) | [rep_counter.py:79-110](../../src/app/rep_counter.py#L79-L110) |
| "Nilai prominence ... batas minimum perubahan sudut dari nilai ekstrem sebelumnya" ([buku hlm 40](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=49)) | [rep_counter.py:93](../../src/app/rep_counter.py#L93), [:105](../../src/app/rep_counter.py#L105) |
| "Kandidat titik balik juga harus memenuhi jarak minimum dari titik balik sejenis sebelumnya" ([buku hlm 40](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=49)) | [rep_counter.py:113-119](../../src/app/rep_counter.py#L113-L119) |
| "cosine similarity ... vektor 11 joint angle ... dengan titik ekstrem sejenis pertama" ([buku hlm 40](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=49)) | [rep_counter.py:5-15](../../src/app/rep_counter.py#L5-L15), [:121-134](../../src/app/rep_counter.py#L121-L134) |
| "Satu repetisi dihitung ketika titik puncak berhasil dikonfirmasi dan titik lembah sudah terkonfirmasi lebih dahulu" ([buku hlm 40](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=49)) | [rep_counter.py:136-140](../../src/app/rep_counter.py#L136-L140) |
| "Proses smoothing hanya digunakan pada modul perhitungan repetisi dan tidak diterapkan pada fitur ... Random Forest" ([buku hlm 41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50)) | buffer menyimpan sudut mentah ([landmark_pipeline.py:165-170](../../client_pipeline/webapp/backend/landmark_pipeline.py#L165-L170)) |
| Prominence 12° / 12° / 14°, jarak 1,6 detik, cosine 0,70 ([buku hlm 41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50), Tabel 3.6) | [rep_counter.py:22-26](../../src/app/rep_counter.py#L22-L26), [landmark_pipeline.py:115](../../client_pipeline/webapp/backend/landmark_pipeline.py#L115) |
| Kode L2.3 (Lampiran 2, [buku hlm 74–75](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=83)) | potongan dari berkas yang sama ([rep_counter.py:5-15](../../src/app/rep_counter.py#L5-L15), [:87-110](../../src/app/rep_counter.py#L87-L110), [:113-140](../../src/app/rep_counter.py#L113-L140)) |
| MAE Persamaan 12 ([buku hlm 21](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=30)), Tabel 4.7 ([buku hlm 56](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=65)) | [B1_repetisi.py:168-169](../../docs/pengujian/B1_repetisi/B1_repetisi.py#L168-L169) |

### Pertanyaan pembuka

**Dosen:** "Bagaimana sistem menghitung repetisi?"

> **Lisan:** Sistem memantau satu sudut utama untuk tiap latihan yaitu lutut untuk squat dan siku untuk bench press dan pinggul untuk deadlift. Sudut dihaluskan dengan rata-rata lima frame lalu dicari puncak dan lembahnya. Sebuah titik balik sah bila perubahan sudutnya cukup besar dan jaraknya cukup jauh dari titik balik sejenis sebelumnya dan polanya mirip. Satu repetisi dihitung saat puncak terkonfirmasi setelah ada lembah.

### Alur (mengikuti kotak Gambar 3.4)

1. **Terima data sudut utama per frame.** `update` ([rep_counter.py:65](../../src/app/rep_counter.py#L65)) menerima sudut dari `primary_angle_for_frame` ([landmark_pipeline.py:155-156](../../client_pipeline/webapp/backend/landmark_pipeline.py#L155-L156)). Ia dipanggil tiap pesan di luar hitung mundur ([:161-163](../../client_pipeline/webapp/backend/landmark_pipeline.py#L161-L163)).
2. **Haluskan sudut dengan rata-rata bergerak 5 frame** ([rep_counter.py:59-63](../../src/app/rep_counter.py#L59-L63), [:77](../../src/app/rep_counter.py#L77)). Bila sudut kosong, dipakai sudut valid terakhir ([:68-75](../../src/app/rep_counter.py#L68-L75)).
3. **Perbarui arah gerakan dan nilai ekstrem** ([:79-110](../../src/app/rep_counter.py#L79-L110)).
4. **Perubahan sudut mencapai prominence (12° / 12° / 14°)?** ([:93](../../src/app/rep_counter.py#L93), [:105](../../src/app/rep_counter.py#L105)). Tidak → frame berikutnya.
5. **Jarak dari titik balik sejenis ≥ 1,6 detik?** ([:113-119](../../src/app/rep_counter.py#L113-L119)). Tidak → kandidat dibuang.
6. **Cosine similarity ≥ 0,70?** ([:121-134](../../src/app/rep_counter.py#L121-L134)). Tidak → kandidat dibuang.
7. **Konfirmasi kandidat titik balik.**
8. **Jenis = puncak?** Tidak (lembah) → **simpan lembah** ([:137-138](../../src/app/rep_counter.py#L137-L138)).
9. **Lembah sudah terdeteksi?** Ya → **tambahkan jumlah repetisi** ([:139-140](../../src/app/rep_counter.py#L139-L140)). Tidak → lanjut.
10. **Kirim hasil jumlah repetisi.** `rep_count` ikut di setiap balasan ([landmark_pipeline.py:197](../../client_pipeline/webapp/backend/landmark_pipeline.py#L197)). Lalu frame berikutnya.

### Masuk dan keluar (contoh nyata)

Contoh: `squat_correct_p1_left45` (467 frame, 15,5 detik) dengan parameter produksi (prominence 12°, jarak 1,6 detik, cosine 0,70). Sudutnya dari berkas CSV video yang sama.

| | Isi |
|---|---|
| **Masuk** | Satu sudut utama per frame (rata-rata lutut kiri dan kanan): 171,9° pada frame 60 (berdiri) dan 102,3° pada frame 99 (turun). Rentang seluruh video 94° sampai 176° |
| **Titik balik** | 9 kandidat lolos prominence (tabel di bawah) |
| **Keluar** | `rep_count` = 4 di akhir video. Label manual menunjukkan 5 segmen konsentrik dan 4 eksentrik |

| No | Jenis | Waktu titik (detik) | Sudut (°) | Terkonfirmasi (detik) | Cosine | Hasil |
|---|---|---|---|---|---|---|
| 1 | puncak | 2,07 | 171,9 | 2,40 | - | jadi acuan puncak; tidak dihitung karena belum ada lembah |
| 2 | lembah | 3,63 | 99,8 | 3,97 | - | jadi acuan lembah; lembah tersimpan |
| 3 | puncak | 5,00 | 170,7 | 5,43 | 0,999 | repetisi 1 |
| 4 | lembah | 6,83 | 98,7 | 7,17 | 0,997 | lembah tersimpan |
| 5 | puncak | 8,36 | 170,1 | 8,80 | 0,999 | repetisi 2 |
| 6 | lembah | 9,76 | 95,9 | 10,53 | 0,996 | lembah tersimpan |
| 7 | puncak | 11,40 | 174,1 | 11,90 | 1,000 | repetisi 3 |
| 8 | lembah | 13,23 | 95,6 | 13,63 | 0,986 | lembah tersimpan |
| 9 | puncak | 14,66 | 176,2 | 15,43 | 0,999 | repetisi 4 |

Catatan:
- Hitungan naik 0,33 sampai 0,77 detik setelah puncak, karena sistem menunggu sudut berubah sebesar prominence.
- Contoh ini kurang satu dari label karena segmen konsentrik pertama (1,3–2,3 detik) berada sebelum lembah pertama.
- Pada bench dan deadlift contoh, sistem justru lebih banyak dari label (lihat B3.16).

### Kode inti 1: sudut utama per frame

([joint_angles.py:153-175](../../src/features/joint_angles.py#L153-L175))

**Tujuan (untuk proyek ini):** memilih satu sudut yang mewakili gerakan (lutut, siku, atau pinggul) dan menggabungkan sisi kiri dan kanan menjadi satu angka per frame. Angka ini adalah masukan penghitung repetisi.

```python
def primary_angle_for_frame(row, exercise, visibility_threshold=VISIBILITY_THRESHOLD):
    """Sudut utama latihan (Tabel 3.6): rata-rata kiri dan kanan, atau satu sisi bila hanya itu yang terlihat."""
    base = PRIMARY_ANGLE_BASE_BY_EXERCISE[exercise]
    triple_l = JOINT_ANGLE_TRIPLES[f"left_{base}"]
    triple_r = JOINT_ANGLE_TRIPLES[f"right_{base}"]

    vis_l = min(landmark_visibility(row, n) for n in triple_l)
    vis_r = min(landmark_visibility(row, n) for n in triple_r)

    angle_l = calculate_angle(*[landmark_xy(row, n) for n in triple_l])
    angle_r = calculate_angle(*[landmark_xy(row, n) for n in triple_r])

    ok_l = vis_l >= visibility_threshold
    ok_r = vis_r >= visibility_threshold

    # rata-rata kiri dan kanan bila keduanya terlihat, kalau tidak pakai sisi yang terlihat
    if ok_l and ok_r:
        return (angle_l + angle_r) / 2.0
    if ok_l:
        return angle_l
    if ok_r:
        return angle_r
    return np.nan
```

**Urutan baca:**
1. `PRIMARY_ANGLE_BASE_BY_EXERCISE` memetakan latihan ke sudutnya (squat lutut, bench siku, deadlift pinggul).
2. `triple_l` dan `triple_r` adalah tiga titik pembentuk sudut kiri dan kanan.
3. `vis_l` dan `vis_r` adalah visibility terendah dari tiga titik itu.
4. Sudut kiri dan kanan dihitung dari x dan y.
5. `ok_l` dan `ok_r` benar bila visibility minimal 0,6.
6. Kedua sisi ok → rata-rata. Satu sisi ok → sisi itu. Tidak ada → kosong.

### Kode inti 2: sudut kosong dan rata-rata bergerak

([rep_counter.py:59-63](../../src/app/rep_counter.py#L59-L63) dan [:68-77](../../src/app/rep_counter.py#L68-L77))

**Tujuan:** menjaga sinyal sudut tetap mulus supaya gangguan kecil dan titik yang hilang sesaat tidak dianggap gerakan.

```python
def _smoothed(self, raw_angle):
    self._history.append(raw_angle)
    if len(self._history) > self.smooth_window:
        self._history.pop(0)
    return float(np.mean(self._history))
...
# sudut kosong: pakai sudut valid terakhir
is_nan = raw_angle is None or (isinstance(raw_angle, float) and np.isnan(raw_angle))
if is_nan:
    if self._last_valid_angle is None:
        return  # belum ada sudut valid: lewati
    raw_angle = self._last_valid_angle
else:
    self._last_valid_angle = raw_angle
# rata-rata bergerak 5 frame (Tabel 3.6)
angle = self._smoothed(raw_angle)
```

**Urutan baca:**
1. `_history` menyimpan sudut terbaru. Saat lebih dari 5, yang tertua dibuang.
2. `np.mean` memberi rata-rata 5 sudut terakhir.
3. Bila sudut kosong, dipakai sudut valid terakhir. Bila belum pernah ada, frame itu dilewati.
4. `angle` yang sudah dihaluskan dipakai untuk semua langkah berikutnya.

### Kode inti 3: arah, nilai ekstrem, dan prominence

([rep_counter.py:79-110](../../src/app/rep_counter.py#L79-L110))

**Tujuan:** mengikuti naik-turunnya sudut dan menandai kandidat titik balik setiap kali sudut berbalik arah cukup besar.

```python
if self._direction is None:
    self._direction = RISING  # arah awal: naik (dikoreksi sendiri oleh data berikutnya)
    self._extreme_value = angle
    self._extreme_time = timestamp_sec
    self._extreme_feature_vector = feature_vector
    return

# arah naik: cari puncak; arah turun: cari lembah
if self._direction == RISING:
    if angle >= self._extreme_value:
        self._extreme_value = angle
        self._extreme_time = timestamp_sec
        self._extreme_feature_vector = feature_vector
    # turun sebesar prominence dari puncak: puncak terkonfirmasi
    elif self._extreme_value - angle >= self.min_prominence_deg:
        self._confirm_extreme("peak", timestamp_sec, self._extreme_feature_vector)
        self._direction = FALLING
        self._extreme_value = angle
        self._extreme_time = timestamp_sec
        self._extreme_feature_vector = feature_vector
else:  # FALLING
    if angle <= self._extreme_value:
        self._extreme_value = angle
        self._extreme_time = timestamp_sec
        self._extreme_feature_vector = feature_vector
    # naik sebesar prominence dari lembah: lembah terkonfirmasi
    elif angle - self._extreme_value >= self.min_prominence_deg:
        self._confirm_extreme("valley", timestamp_sec, self._extreme_feature_vector)
        self._direction = RISING
        self._extreme_value = angle
        self._extreme_time = timestamp_sec
        self._extreme_feature_vector = feature_vector
```

**Urutan baca:**
1. Arah awal dianggap naik dan akan terkoreksi sendiri oleh data berikutnya.
2. Arah naik: bila sudut lebih besar atau sama dengan ekstrem, ekstrem diperbarui. Bila sudut turun minimal sebesar prominence dari ekstrem, kandidat puncak diperiksa lewat `_confirm_extreme`.
3. Sesudah itu arah menjadi turun dan ekstrem baru dimulai dari sudut saat itu.
4. Arah turun bekerja sama persis tetapi untuk lembah.
5. Waktu dan 11 sudut pada titik ekstrem ikut disimpan untuk gerbang jarak dan cosine.

### Kode inti 4: cosine similarity (Persamaan 4)

([rep_counter.py:5-15](../../src/app/rep_counter.py#L5-L15), sama dengan Kode L2.3 [buku hlm 74](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=83))

**Tujuan:** mengukur apakah pola 11 sudut pada kandidat titik balik mirip dengan titik balik sejenis yang pertama. Hasilnya dipakai sebagai gerbang dengan ambang 0,70.

```python
def _cosine_similarity(a, b):
    """Persamaan 4: cosine similarity dua vektor sudut; sudut kosong (NaN) diabaikan, minimal 3 sudut terisi."""
    keys = [k for k in a if k in b and a[k] == a[k] and b[k] == b[k]]  # k==k -> bukan NaN
    if len(keys) < 3:  # kurang dari 3 sudut terisi: tidak dibandingkan
        return None
    va = np.array([a[k] for k in keys], dtype=float)
    vb = np.array([b[k] for k in keys], dtype=float)
    denom = np.linalg.norm(va) * np.linalg.norm(vb)
    if denom == 0:
        return None
    return float(np.clip(np.dot(va, vb) / denom, -1.0, 1.0))
```

**Urutan baca:**
1. `keys` adalah nama sudut yang terisi di kedua vektor.
2. Kurang dari 3 sudut → `None`, artinya tidak dibandingkan dan tidak menolak.
3. `va` dan `vb` adalah dua deretan angka (sudut dalam derajat).
4. `denom` adalah panjang vektor pertama dikali panjang vektor kedua. Nol → `None`.
5. `np.dot(va, vb) / denom` adalah isi Persamaan 4, dibatasi antara −1 dan 1.

### Kode inti 5: konfirmasi titik balik dan aturan hitung

([rep_counter.py:112-140](../../src/app/rep_counter.py#L112-L140), sama dengan Kode L2.3 [buku hlm 75](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=84))

**Tujuan:** menyaring kandidat lewat dua gerbang (jarak dan cosine), lalu menambah hitungan bila sebuah puncak terkonfirmasi setelah ada lembah.

```python
def _confirm_extreme(self, kind, timestamp_sec, feature_vector=None):
    last_time = self._last_peak_time if kind == "peak" else self._last_valley_time
    if last_time is not None and timestamp_sec - last_time < self.min_distance_sec:
        return  # terlalu dekat dengan titik balik sejenis sebelumnya: abaikan
    if kind == "peak":
        self._last_peak_time = timestamp_sec
    else:
        self._last_valley_time = timestamp_sec

    # gerbang cosine (Persamaan 4): bandingkan dengan titik ekstrem sejenis yang pertama
    if self.min_pattern_similarity is not None and feature_vector is not None:
        template = self._peak_template if kind == "peak" else self._valley_template
        if template is None:
            # titik ekstrem pertama menjadi acuan dan langsung lolos
            if kind == "peak":
                self._peak_template = feature_vector
            else:
                self._valley_template = feature_vector
        else:
            sim = _cosine_similarity(feature_vector, template)
            if sim is not None and sim < self.min_pattern_similarity:
                self.rejected_by_pattern += 1
                return  # pola beda dari acuan: bukan repetisi

    # satu repetisi = puncak terkonfirmasi setelah ada lembah
    if kind == "valley":
        self._seen_valley = True
    elif kind == "peak" and self._seen_valley:
        self.rep_count += 1
```

**Urutan baca:**
1. Gerbang jarak: bandingkan waktu dengan titik balik sejenis sebelumnya. Kurang dari 1,6 detik → kandidat dibuang. Puncak dan lembah punya penghitung waktu sendiri-sendiri.
2. Bila lolos, waktunya dicatat.
3. Gerbang cosine (hanya bila ambang diberikan): kandidat pertama sejenis menjadi acuan dan langsung lolos. Kandidat berikutnya dibandingkan dengan acuan itu, dan di bawah 0,70 ditolak.
4. Lembah yang lolos menyalakan `_seen_valley`.
5. Puncak yang lolos saat `_seen_valley` menyala menambah `rep_count`.

### Kode inti 6: cara mengukur (MAE, Persamaan 12)

([B1_repetisi.py:78-92](../../docs/pengujian/B1_repetisi/B1_repetisi.py#L78-L92) dan [:168-169](../../docs/pengujian/B1_repetisi/B1_repetisi.py#L168-L169))

**Tujuan:** menjalankan penghitung yang sama pada video berlabel, lalu menilai selisih hitungannya terhadap hitungan sebenarnya dengan MAE relatif.

```python
def hitung(kode, frame, prominence, jarak):
    c = OnlineRepCounter(kode, min_prominence_deg=float(prominence), min_distance_sec=float(jarak),
                         min_pattern_similarity=COSINE)
    for t, utama, sudut in frame:
        c.update(utama, t, feature_vector=sudut)
    return c.rep_count

def gt_konsentrik(t, fase, min_t):
    jumlah, sebelumnya = 0, False
    for ti, f in zip(t, fase):
        sekarang = f == "concentric"
        jumlah += int(sekarang and not sebelumnya and ti >= min_t)
        sebelumnya = sekarang
    return jumlah
...
err = [abs(b["sistem"] - b["sebenarnya"]) / b["sebenarnya"] for b in baris]
mae = float(np.mean(err))
```

**Urutan baca:**
1. `hitung` membuat penghitung produksi dengan prominence dan jarak dari satu set parameter, plus cosine 0,70. Lalu ia menyuapkan sudut tiap frame seperti di aplikasi.
2. `gt_konsentrik` menghitung berapa kali fase berganti menjadi konsentrik. Itulah hitungan sebenarnya per video.
3. `err` adalah selisih mutlak dibagi hitungan sebenarnya, per video.
4. `mae` adalah rata-rata `err` untuk semua video satu latihan.

### Tabel parameter

**Dari Tabel 3.6 ([buku hlm 41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50)):**

| Parameter | Nilai buku | Baris kode |
|---|---|---|
| Sudut utama squat / bench press / deadlift | lutut / siku / pinggul | [joint_angles.py:76-81](../../src/features/joint_angles.py#L76-L81) |
| Smoothing | rata-rata bergerak 5 frame | [rep_counter.py:33](../../src/app/rep_counter.py#L33), [:59-63](../../src/app/rep_counter.py#L59-L63) |
| Prominence squat / bench press / deadlift | 12° / 12° / 14° | [rep_counter.py:22-26](../../src/app/rep_counter.py#L22-L26) |
| Jarak minimum titik balik | 1,6 detik | [rep_counter.py:23-25](../../src/app/rep_counter.py#L23-L25), [:113-115](../../src/app/rep_counter.py#L113-L115) |
| Cosine similarity, ambang minimum | 0,70 | [landmark_pipeline.py:115](../../client_pipeline/webapp/backend/landmark_pipeline.py#L115), [rep_counter.py:122-134](../../src/app/rep_counter.py#L122-L134) |

**Yang tidak ada di Tabel 3.6 (jawab sebagai fakta kode):**
- Sudut kosong diganti sudut valid terakhir, dan bila belum ada frame dilewati ([rep_counter.py:68-75](../../src/app/rep_counter.py#L68-L75)).
- Arah awal dianggap naik ([:80](../../src/app/rep_counter.py#L80)).
- Cosine butuh minimal 3 sudut terisi, kalau kurang kandidat tidak ditolak ([:7-9](../../src/app/rep_counter.py#L7-L9)).
- Bila ambang cosine tidak diberikan, gerbangnya mati ([:42](../../src/app/rep_counter.py#L42)). Server memberi 0,70 ([landmark_pipeline.py:115](../../client_pipeline/webapp/backend/landmark_pipeline.py#L115)).
- Bendera "lembah sudah terlihat" tidak pernah dimatikan lagi ([:55](../../src/app/rep_counter.py#L55), [:136-140](../../src/app/rep_counter.py#L136-L140)).

### Angka nyata (hitungan tambahan memakai kode resmi, bukan pengujian di buku)

| Angka | Nilai |
|---|---|
| Squat contoh (467 frame, 15,5 detik) | label 5 segmen konsentrik; sistem 4; 9 kandidat dan semuanya lolos jarak; 0 ditolak cosine |
| Bench contoh (984 frame, 32,7 detik) | label 7; sistem 10; 25 kandidat, 4 ditolak jarak; 3 puncak terhitung di luar bagian berlabel (±3,9; ±28,0; ±30,1 detik) |
| Deadlift contoh (1.024 frame, 34,1 detik) | label 6; sistem 8; 21 kandidat, 4 ditolak jarak; 2 puncak terhitung di luar bagian berlabel (±4,2 dan ±31,0 detik) |
| Jeda dari titik sampai terkonfirmasi (squat contoh) | 0,33 sampai 0,77 detik |
| Seluruh 81 video data tuning | 1.216 kandidat lolos prominence; 155 ditolak jarak (12,7%); 0 ditolak cosine; 1.061 dikonfirmasi |
| Nilai cosine yang dihitung (997 nilai) | median 0,987; persentil ke-5 0,835 |
| MAE dengan gerbang cosine nyala lawan mati | sama persis: 0,2204 / 0,1834 / 0,1654; 0 dari 81 video berbeda hitungannya |
| Bias rata-rata sistem dikurangi label, Set 3 (`B1_terminal.log`) | squat −0,81; bench +0,26; deadlift +0,30 |
| Resmi, Tabel 4.7 ([buku hlm 56](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=65)) | Set 3: 0,2204 (squat), 0,1834 (bench), 0,1654 (deadlift) |
| Resmi, Tabel 4.10 ([buku hlm 59](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=68)) | MAE aplikasi 0,148 (v1) dan 0,137 (v2); hitungan kurang 1 pada 14 dari 19 video (v1) dan 13 dari 19 (v2) |

### Contoh angka kecil untuk Persamaan 4 dan 12

- **Persamaan 4 (mainan, bukan data video):** A = (3, 4) dan B = (4, 3). Hasil kali titik 3×4 + 4×3 = 24. Panjang A = 5 dan panjang B = 5. Jadi cos = 24 / 25 = 0,96. Pada video contoh vektornya 11 angka dan nilainya 0,986 sampai 1,000.
- **Persamaan 12 (data contoh):** kesalahan relatif per video = |sistem − sebenarnya| / sebenarnya. Squat contoh |4 − 5| / 5 = 0,2. Bench contoh |10 − 7| / 7 = 0,4286. Deadlift contoh |8 − 6| / 6 = 0,3333. MAE satu latihan adalah rata-rata nilai ini untuk 27 video latihan itu (Tabel 4.7).

### Jejak "bahasa kode" dari diskusi (23 November)

Bagian ini memuat penjelasan tambahan yang muncul saat B3 dibahas: di kode mana titik balik dicek, kenapa nilai ekstrem terus diperbarui, apa yang tersimpan setelah titik balik sah, bagaimana cosine bekerja, MAE, dan FFT. Semua jejak memakai kelas asli `OnlineRepCounter` dengan penghalusan dimatikan supaya angkanya terbaca. Skripnya ada di [Lampiran](#skrip-jejak-titik-balik). Itu hitungan tambahan, bukan pengujian di buku.

#### Jejak 1. Di kode mana titik balik dicek, dan kenapa ekstrem terus diperbarui

Cara Anda berpikir **sudah benar**, dan itu persis yang kode lakukan. Titik balik adalah nilai tertinggi atau terendah, dan syaratnya selisih dari nilai itu ≥ prominence. Contoh Anda "172 lalu 160" lolos karena 172 − 160 = 12, dan 12 ≥ 12 (kodenya memakai `>=`, jadi sama dengan tetap lolos).

**Pengecekannya ada di dua baris.** Tidak ada fungsi bernama "cek titik balik":
- [rep_counter.py:93](../../src/app/rep_counter.py#L93): `elif self._extreme_value - angle >= self.min_prominence_deg` (puncak).
- [rep_counter.py:105](../../src/app/rep_counter.py#L105): `elif angle - self._extreme_value >= self.min_prominence_deg` (lembah).

**Kenapa terasa tidak nyambung.** Kode membaca satu frame demi satu frame, dan sudut tidak melompat dari 172 ke 160. Ia turun sekitar 1 sampai 4° per frame. Pada frame ke-2 setelah puncak, kode belum tahu bahwa 172 itu puncak. Karena itu `_extreme_value` berfungsi sebagai **ingatan nilai tertinggi (atau terendah) sejauh ini**, yaitu calon titik balik. Ingatan itu harus terus diperbarui, kalau tidak ia akan macet di angka pertama.

Setiap frame ada tiga kemungkinan. Contoh untuk arah naik (mencari puncak), baris [rep_counter.py:87-98](../../src/app/rep_counter.py#L87-L98):

```python
if self._direction == RISING:
    if angle >= self._extreme_value:
        self._extreme_value = angle
        self._extreme_time = timestamp_sec
        self._extreme_feature_vector = feature_vector
    # turun sebesar prominence dari puncak: puncak terkonfirmasi
    elif self._extreme_value - angle >= self.min_prominence_deg:
        self._confirm_extreme("peak", timestamp_sec, self._extreme_feature_vector)
        self._direction = FALLING
        self._extreme_value = angle
        self._extreme_time = timestamp_sec
        self._extreme_feature_vector = feature_vector
```

- **(a)** Baris 88–91: sudut masih lebih tinggi atau sama dengan ingatan, jadi ingatan pindah ke sudut baru. Belum titik balik.
- **(b)** Baris 93 adalah pengecekannya. Baris 94 mengonfirmasi, lalu baris 95–98 menyiapkan pencarian berikutnya.
- **(c)** Tidak ada barisnya: sudut turun tetapi kurang dari prominence, jadi tidak terjadi apa-apa dan sistem menunggu.

**Contoh Anda: 120, 100, 90, 110** (arah turun, mencari lembah, prominence 12):

| Sudut masuk | Pengecekan | Yang terjadi | Ingatan sesudahnya |
|---|---|---|---|
| 120 | awal | ingatan mulai dari 120 | 120 |
| 100 | 100 ≤ 120 | ingatan turun | 100 |
| 90 | 90 ≤ 100 | ingatan turun | 90 |
| 110 | 110 − 90 = 20 ≥ 12 | **lembah 90 dikonfirmasi**; arah jadi naik | 110 (dimulai ulang) |

**Titik baliknya 90**, bukan 110. Yang disimpan sebagai titik balik adalah nilai 90, waktunya, dan 11 sudut pada saat itu. Angka 110 hanya sudut yang membuat sistem yakin, dan waktunya dipakai sebagai waktu konfirmasi.

Pada data nyata (squat contoh, puncak pertama), sudut turun bertahap dan ingatan tetap di 171,9:

| t (detik) | Sudut (dihaluskan) | Ingatan puncak | Selisih (ingatan − sudut) | Yang terjadi |
|---|---|---|---|---|
| 2,07 | 171,9 | 171,8 → 171,9 | -0,0 | sudut lebih tinggi, ingatan naik (inilah puncaknya) |
| 2,10 | 171,6 | 171,9 | 0,2 | tunggu |
| 2,20 | 170,2 | 171,9 | 1,6 | tunggu |
| 2,27 | 168,1 | 171,9 | 3,8 | tunggu |
| 2,33 | 163,9 | 171,9 | 7,9 | tunggu |
| 2,37 | 161,5 | 171,9 | 10,4 | tunggu |
| 2,40 | 158,7 | 171,9 | 13,2 | **≥ 12, puncak 171,9 dikonfirmasi** |
| 2,43 | 155,8 | 158,7 | - | ingatan dimulai ulang dari 158,7, arah turun, mulai cari lembah |

Itulah jeda 0,33 detik antara puncak dan hitungan yang kita lihat di B3. Selisih di tabel ini dibulatkan dari angka kode.

**Kenapa ingatan dimulai ulang dari sudut saat ini setelah konfirmasi (baris 96)?** Pencarian berikutnya untuk jenis yang berlawanan. Kalau ingatan tetap 171,9 saat arah turun, sudut berikutnya langsung dianggap "lebih rendah dari ingatan" tanpa arti. Ingatan harus mulai dari titik tempat pencarian baru dimulai. Baris-baris `_extreme_time` dan `_extreme_feature_vector` ikut berpindah karena keduanya milik ingatan yang sama.

#### Jejak 2. Pembacaan dalam bahasa kode, dan kenapa puncaknya 171,9 bukan 158,7

**Pembacaan Anda benar (dalam bahasa kode)**

Untuk `_direction == RISING`:

1. `if angle >= self._extreme_value` salah karena sudut lebih kecil. Python lanjut ke `elif self._extreme_value - angle >= self.min_prominence_deg` ([rep_counter.py:93](../../src/app/rep_counter.py#L93)).
2. Contoh Anda: 120 − 100 = 20, dan 20 ≥ 12 benar, jadi `self._confirm_extreme("peak", ...)` dipanggil.
3. Di dalam `_confirm_extreme`: gerbang jarak lolos, gerbang cosine lolos. Lalu aturan hitung: `kind == "peak"` tetapi `self._seen_valley` masih `False`, jadi `rep_count` **tidak** bertambah.
4. Kembali ke `update`: `self._direction = FALLING` dan `self._extreme_value = angle` (baris 95–96).

`elif` itu hanya dicek kalau `if angle >= ...` salah, artinya sudut sudah di bawah ingatan. Kalau selisihnya belum mencapai prominence, tidak ada baris yang dijalankan.

**"Kok puncaknya 171,9, bukan 158,7?"**

Pada baris tabel t = 2,40 isi variabelnya begini:
- `angle` = 158,7 adalah sudut frame ini.
- `self._extreme_value` = 171,9 adalah ingatan nilai tertinggi.
- Pengecekannya: 171,9 − 158,7 = 13,2 ≥ 12, jadi **puncaknya adalah `_extreme_value` (171,9)**. Angka 158,7 hanya sudut yang membuktikan sudut sudah turun cukup jauh.
- Sesudah konfirmasi, baris 96 menjalankan `self._extreme_value = angle`, jadi isinya berganti menjadi 158,7. Variabel yang sama sekarang menjadi **calon lembah**, titik awal pencarian lembah.

Itu sebabnya baris berikutnya pada tabel contoh menampilkan 158,7 di kolom "ingatan". Nama kolom "ingatan puncak" di tabel itu menyesatkan setelah konfirmasi, karena isinya sudah berganti peran. Satu hal lagi: `_confirm_extreme` **tidak** menerima angka 171,9. Ia menerima `self._extreme_feature_vector` (11 sudut pada frame puncak, t = 2,07) dan `timestamp_sec` (waktu saat konfirmasi, t = 2,40). Angka 171,9 hanya dipakai untuk pengecekan di baris 93.

#### Jejak 3. Dua repetisi, baris demi baris

**Jejak dua repetisi (bahasa kode)**

Dijalankan kelas asli `OnlineRepCounter` dengan pencatat tambahan, prominence 12, jarak 1,6 detik, cosine 0,70, dan tanpa smoothing supaya angkanya terbaca. Deretannya: berdiri, turun, naik, turun, naik, lalu mulai turun lagi. Baris keadaan hanya ditampilkan setelah titik balik, supaya lebih pendek.

```
t= 0.0 angle=170  arah awal -> _direction = RISING; _extreme_value = 170
t= 0.5 angle=168  RISING, elif 170 - 168 = 2 < 12 -> tunggu
t= 1.0 angle=160  RISING, elif 170 - 160 = 10 < 12 -> tunggu
t= 1.5 angle=150  RISING, elif 170 - 150 = 20 >= 12 -> _confirm_extreme('peak')
        _confirm_extreme('peak', t=1.5)
          gerbang jarak : belum ada peak sebelumnya -> lolos
          gerbang cosine: _peak_template masih None -> vektor ini jadi acuan, lolos
          aturan hitung : peak dan _seen_valley=False -> belum dihitung
                      -> arah=falling _extreme_value=150 _seen_valley=False rep_count=0
t= 2.0 angle=130  FALLING, angle <= _extreme_value -> _extreme_value = 130
t= 2.5 angle=110  FALLING, angle <= _extreme_value -> _extreme_value = 110
t= 3.0 angle=100  FALLING, angle <= _extreme_value -> _extreme_value = 100
t= 3.5 angle=98   FALLING, angle <= _extreme_value -> _extreme_value = 98
t= 4.0 angle=100  FALLING, elif 100 - 98 = 2 < 12 -> tunggu
t= 4.5 angle=112  FALLING, elif 112 - 98 = 14 >= 12 -> _confirm_extreme('valley')
        _confirm_extreme('valley', t=4.5)
          gerbang jarak : belum ada valley sebelumnya -> lolos
          gerbang cosine: _valley_template masih None -> vektor ini jadi acuan, lolos
          aturan hitung : valley -> _seen_valley = True
                      -> arah=rising _extreme_value=112 _seen_valley=True rep_count=0
t= 5.0 angle=130  RISING, angle >= _extreme_value -> _extreme_value = 130
t= 5.5 angle=150  RISING, angle >= _extreme_value -> _extreme_value = 150
t= 6.0 angle=168  RISING, angle >= _extreme_value -> _extreme_value = 168
t= 6.5 angle=172  RISING, angle >= _extreme_value -> _extreme_value = 172
t= 7.0 angle=170  RISING, elif 172 - 170 = 2 < 12 -> tunggu
t= 7.5 angle=155  RISING, elif 172 - 155 = 17 >= 12 -> _confirm_extreme('peak')
        _confirm_extreme('peak', t=7.5)
          gerbang jarak : 7.5 - 1.5 = 6 >= 1.6 -> lolos
          gerbang cosine: cosine terhadap _peak_template = 1.000 >= 0.7 -> lolos
          aturan hitung : peak dan _seen_valley=True -> rep_count + 1
                      -> arah=falling _extreme_value=155 _seen_valley=True rep_count=1
t= 8.0 angle=130  FALLING, angle <= _extreme_value -> _extreme_value = 130
t= 8.5 angle=105  FALLING, angle <= _extreme_value -> _extreme_value = 105
t= 9.0 angle=100  FALLING, angle <= _extreme_value -> _extreme_value = 100
t= 9.5 angle=102  FALLING, elif 102 - 100 = 2 < 12 -> tunggu
t=10.0 angle=118  FALLING, elif 118 - 100 = 18 >= 12 -> _confirm_extreme('valley')
        _confirm_extreme('valley', t=10)
          gerbang jarak : 10 - 4.5 = 5.5 >= 1.6 -> lolos
          gerbang cosine: cosine terhadap _valley_template = 1.000 >= 0.7 -> lolos
          aturan hitung : valley -> _seen_valley = True
                      -> arah=rising _extreme_value=118 _seen_valley=True rep_count=1
t=10.5 angle=145  RISING, angle >= _extreme_value -> _extreme_value = 145
t=11.0 angle=170  RISING, angle >= _extreme_value -> _extreme_value = 170
t=11.5 angle=173  RISING, angle >= _extreme_value -> _extreme_value = 173
t=12.0 angle=171  RISING, elif 173 - 171 = 2 < 12 -> tunggu
t=12.5 angle=158  RISING, elif 173 - 158 = 15 >= 12 -> _confirm_extreme('peak')
        _confirm_extreme('peak', t=12.5)
          gerbang jarak : 12.5 - 7.5 = 5 >= 1.6 -> lolos
          gerbang cosine: cosine terhadap _peak_template = 1.000 >= 0.7 -> lolos
          aturan hitung : peak dan _seen_valley=True -> rep_count + 1
                      -> arah=falling _extreme_value=158 _seen_valley=True rep_count=2

HASIL: rep_count = 2
```

Cara membacanya:
- **t = 1,5:** puncak pertama (berdiri di t = 0) dikonfirmasi tetapi **tidak dihitung**, karena `_seen_valley` masih `False`. Vektor 11 sudut jadi `_peak_template`.
- **t = 4,5:** lembah pertama dikonfirmasi, `_seen_valley = True`, dan `_valley_template` terisi.
- **t = 7,5:** puncak sebenarnya di t = 6,5 (172) baru dikonfirmasi sekarang, saat sudut sudah turun 17°. `rep_count` jadi **1**, yaitu akhir squat pertama.
- **t = 10,0:** lembah kedua dikonfirmasi.
- **t = 12,5:** puncak di t = 11,5 (173) dikonfirmasi, `rep_count` jadi **2**, yaitu akhir squat kedua.

Jadi setiap repetisi terhitung saat **turunan berikutnya** sudah 12° dari puncak. Kalau deretannya berhenti di t = 12,0 (sudut 171, belum turun), `rep_count` tetap 1. Itulah asal "kurang satu". Variabel `_extreme_value` selalu berganti peran: ia naik terus selama `RISING`, lalu melompat ke sudut saat konfirmasi dan mulai turun terus selama `FALLING`.

#### Jejak 4. Lembah juga dari ekstrem, apa yang tersimpan, dan aturan hitung

**Ya, lembah juga diambil dari "ekstrem".** Variabelnya sama, arahnya berlawanan. Saat `_direction == FALLING`, `_extreme_value` adalah sudut **terendah** sejauh ini, yaitu calon lembah (pada contoh: 98). Pengecekannya di [baris 105](../../src/app/rep_counter.py#L105): `angle - _extreme_value >= prominence`, jadi 112 − 98 = 14 ≥ 12, dan lembah 98 dikonfirmasi.

**Tidak ada variabel `puncak = 171`.** Angka 171 hanya hidup di `_extreme_value` sampai puncaknya dikonfirmasi, lalu [baris 96](../../src/app/rep_counter.py#L96) menimpanya. Program tidak perlu menyimpan nilai itu. Yang dicatat dari titik balik adalah hal-hal di tabel ini:

| Variabel | Isi | Diisi di | Dipakai untuk |
|---|---|---|---|
| `_extreme_value` | sudut tertinggi (RISING) atau terendah (FALLING) sejauh ini, yaitu calon puncak atau calon lembah | diperbarui di [89](../../src/app/rep_counter.py#L89) dan [101](../../src/app/rep_counter.py#L101); dimulai ulang di [96](../../src/app/rep_counter.py#L96) dan [108](../../src/app/rep_counter.py#L108) | pengecekan prominence (93 dan 105); **tidak disimpan setelah konfirmasi** |
| `_extreme_feature_vector` | 11 sudut pada frame calon titik balik | [91](../../src/app/rep_counter.py#L91) dan [103](../../src/app/rep_counter.py#L103) | dikirim ke `_confirm_extreme` untuk cosine |
| `_extreme_time` | waktu calon titik balik | [90](../../src/app/rep_counter.py#L90) dan [102](../../src/app/rep_counter.py#L102) | hanya dicatat; tidak dipakai keputusan apa pun |
| `_last_peak_time`, `_last_valley_time` | waktu **konfirmasi** puncak atau lembah terakhir | [117](../../src/app/rep_counter.py#L117) dan [119](../../src/app/rep_counter.py#L119) | gerbang jarak (113–115) |
| `_peak_template`, `_valley_template` | 11 sudut pada puncak atau lembah **pertama** | [127](../../src/app/rep_counter.py#L127) dan [129](../../src/app/rep_counter.py#L129) | gerbang cosine |
| `_seen_valley` | sudah pernah ada lembah terkonfirmasi | [138](../../src/app/rep_counter.py#L138) | aturan hitung (139) |
| `rep_count` | jumlah repetisi | [140](../../src/app/rep_counter.py#L140) | hasil yang dikirim ke browser |

Jadi calon puncak dan calon lembah dicatat oleh dua blok yang kembar: `if angle >= ...` ([88–91](../../src/app/rep_counter.py#L88-L91)) dan `if angle <= ...` ([100–103](../../src/app/rep_counter.py#L100-L103)). Yang sudah terkonfirmasi dicatat oleh `_confirm_extreme` ([112–140](../../src/app/rep_counter.py#L112-L140)).

**Hitungan dua repetisi dalam bentuk tabel** (baris yang sama dengan jejak tadi, hasil dari kelas asli):

| t | sudut | `_extreme_value` sebelum | Pengecekan | `_direction` sesudah | `_extreme_value` sesudah | `_seen_valley` | `rep_count` |
|---|---|---|---|---|---|---|---|
| 0,0 | 170 | None | awal | RISING | 170 | False | 0 |
| 1,0 | 160 | 170 | 170 − 160 = 10 < 12, tunggu | RISING | 170 | False | 0 |
| **1,5** | 150 | 170 | 170 − 150 = 20 ≥ 12: **puncak 170 dikonfirmasi** (belum dihitung) | FALLING | 150 | False | 0 |
| 3,5 | 98 | 100 | 98 ≤ 100, ekstrem ikut turun (**lembah sementara 98**) | FALLING | 98 | False | 0 |
| 4,0 | 100 | 98 | 100 − 98 = 2 < 12, tunggu | FALLING | 98 | False | 0 |
| **4,5** | 112 | 98 | 112 − 98 = 14 ≥ 12: **lembah 98 dikonfirmasi** | RISING | 112 | True | 0 |
| 6,5 | 172 | 168 | 172 ≥ 168, ekstrem ikut naik (**puncak sementara 172**) | RISING | 172 | True | 0 |
| **7,5** | 155 | 172 | 172 − 155 = 17 ≥ 12: **puncak 172 dikonfirmasi** | FALLING | 155 | True | **1** |
| 9,0 | 100 | 105 | 100 ≤ 105, ekstrem ikut turun | FALLING | 100 | True | 1 |
| **10,0** | 118 | 100 | 118 − 100 = 18 ≥ 12: **lembah 100 dikonfirmasi** | RISING | 118 | True | 1 |
| 11,5 | 173 | 170 | 173 ≥ 170, ekstrem ikut naik | RISING | 173 | True | 1 |
| **12,5** | 158 | 173 | 173 − 158 = 15 ≥ 12: **puncak 173 dikonfirmasi** | FALLING | 158 | True | **2** |

Yang tercatat di dalam `_confirm_extreme` pada tiap konfirmasi:

| Konfirmasi | `_last_peak_time` | `_last_valley_time` | `_peak_template` | `_valley_template` |
|---|---|---|---|---|
| t = 1,5 puncak | 1,5 | None | **terisi**: vektor 11 sudut di t = 0,0 (sudut 170) | None |
| t = 4,5 lembah | 1,5 | 4,5 | tetap | **terisi**: vektor di t = 3,5 (sudut 98) |
| t = 7,5 puncak | 7,5 | 4,5 | tetap (puncak pertama) | tetap |
| t = 10,0 lembah | 7,5 | 10,0 | tetap | tetap (lembah pertama) |
| t = 12,5 puncak | 12,5 | 10,0 | tetap | tetap |

Ringkasnya: puncak atau lembah itu adalah isi `_extreme_value` tepat sebelum dikonfirmasi. Sesudah konfirmasi yang tersisa hanya waktu konfirmasinya, vektor 11 sudut dari titik pertama sebagai acuan, bendera `_seen_valley`, dan `rep_count`.

**Ya, benar.** Setelah lembah pertama terkonfirmasi, `_seen_valley` menjadi `True` dan tidak pernah kembali ke `False`. Sesudah itu, bagian hitung hanya melihat `kind` ([rep_counter.py:136-140](../../src/app/rep_counter.py#L136-L140)):

```python
# satu repetisi = puncak terkonfirmasi setelah ada lembah
if kind == "valley":
    self._seen_valley = True
elif kind == "peak" and self._seen_valley:
    self.rep_count += 1
```

| `kind` | `_seen_valley` sebelum | Yang terjadi | `rep_count` |
|---|---|---|---|
| "valley" | False | `_seen_valley = True` | tetap |
| "valley" | True | tetap True | tetap |
| "peak" | False | tidak ada baris yang dijalankan (puncak pertama) | tetap |
| "peak" | True | `rep_count += 1` | **+1** |

`kind` berasal dari arah. `update` mengirim `"peak"` dari cabang RISING ([baris 94](../../src/app/rep_counter.py#L94)) dan `"valley"` dari cabang FALLING ([baris 106](../../src/app/rep_counter.py#L106)). Jadi lembah tidak menambah hitungan, dan puncak menambah asal sudah pernah ada lembah. Itu sama dengan kalimat buku [buku hlm 40](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=49): "Satu repetisi dihitung ketika titik puncak berhasil dikonfirmasi dan titik lembah sudah terkonfirmasi lebih dahulu."

Dua catatan:
1. Bagian ini hanya dicapai kalau kandidat sudah lolos gerbang jarak dan cosine. Kalau ditolak, kode `return` lebih awal di [baris 115](../../src/app/rep_counter.py#L115) atau [baris 134](../../src/app/rep_counter.py#L134) dan tidak sampai ke sini.
2. Karena bendera tidak pernah direset, kode tidak memeriksa apakah di antara dua puncak ada lembah baru yang lolos. Ia mengandalkan arah yang selalu bergantian. Di tabel dua repetisi tadi: dua baris "lembah dikonfirmasi" (t = 4,5 dan 10,0) tidak mengubah `rep_count`. Puncak di t = 1,5 tidak menambah karena `_seen_valley` masih `False`. Puncak di t = 7,5 dan 12,5 menambah.

#### Jejak 5. Cosine: acuan, puncak dengan puncak, feature_vector dan template

**Acuan berubah atau ikut yang awal? Dan kalau acuan awal salah?**

**Ikut yang awal terus.** Acuan hanya diisi satu kali, dari titik balik sejenis yang pertama, lalu tidak pernah diganti sampai sesi selesai. Di kode: `if template is None:` menyimpan, dan `else:` hanya membandingkan. Tidak ada baris yang memperbarui acuan.

- **"Makin lama":** cosine tidak melihat waktu atau kecepatan, hanya 11 sudut di titik itu. Tempo yang melambat tidak berpengaruh. Yang berpengaruh hanya pose di titik itu (misalnya squat makin dangkal). Di 81 video tidak ada penurunan: median kemiripan separuh awal 0,9899 dan separuh akhir 0,9895.
- **Kalau acuan awal salah:** tidak ada mekanisme koreksi, dan itu keterbatasan rancangan. Secara teori, acuan yang sangat berbeda bisa membuat titik balik yang benar ditolak. Di data kami tidak terjadi (hitungan tambahan memakai kode resmi, bukan di buku):

| Pemeriksaan | Hasil |
|---|---|
| Acuan pertama berasal dari gerakan persiapan sebelum set | squat 33%, bench 65%, deadlift 69% (pengujian B1 menghitung seluruh video dari detik nol) |
| Nilai cosine yang benar-benar diuji (857 nilai) | terendah 0,728; tidak ada yang di bawah 0,70; median 0,990 |
| Acuan puncak dibandingkan dengan acuan lembah (jenis berbeda) | median 0,94 sampai 0,96 |
| Acuan sengaja ditukar (puncak memakai vektor lembah dan sebaliknya) | 9 kandidat ditolak di seluruh 81 video; 0 video berubah hitungannya |

Jadi gerbang cosine terlalu longgar untuk membedakan pose, dan akibatnya acuan yang salah pun hampir tidak berbahaya. Dugaan (belum diuji lain), sudut dalam derajat semuanya positif sehingga arah vektor 11 sudut tetap mirip walau pose berbeda. Jangan klaim gerbang ini melindungi hitungan.

**Cosine membandingkan puncak dengan puncak, atau lembah dengan lembah?**

**Sejenis saja.** Ada dua acuan terpisah: `_peak_template` dan `_valley_template`. Puncak dibandingkan dengan puncak pertama, dan lembah dengan lembah pertama. Puncak tidak pernah dibandingkan dengan lembah. Buku menulis hal yang sama: "titik ekstrem sejenis pertama" ([buku hlm 40](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=49)).

**`feature_vector` dan `template`**

**Pemahaman Anda benar sampai bagian terakhir.**
- `feature_vector` adalah yang sekarang: 11 sudut mentah (nama sudut → derajat) di frame titik ekstrem kandidat saat ini. Bukan 363 fitur.
- `template` adalah acuan: 11 sudut dari titik balik sejenis yang pertama.
- **Koreksi:** `feature_vector` yang sekarang **tidak** menjadi `template` berikutnya. Hanya yang pertama yang disimpan. Yang berikutnya dibandingkan lalu dibuang.

| Kandidat | Yang terjadi |
|---|---|
| Puncak 1 | `_peak_template` masih kosong, jadi vektornya disimpan sebagai acuan dan langsung lolos |
| Puncak 2 | dibandingkan dengan puncak 1 |
| Puncak 3 | dibandingkan dengan puncak 1 (bukan puncak 2) |
| Lembah 1, 2, 3, ... | cara yang sama dengan `_valley_template` |

**Cosine membandingkan acuan pertama dengan semuanya**

**Ya, itu sesuai buku.** Setiap titik balik sejenis berikutnya selalu dibandingkan dengan titik balik sejenis yang **pertama**, bukan dengan yang sebelumnya. Bunyi buku [buku hlm 40](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=49): "membandingkan vektor 11 joint angle pada kandidat titik balik dengan titik ekstrem sejenis pertama yang telah dikonfirmasi pada sesi tersebut". "Dengan semuanya" berarti semua titik balik sejenis sesudah yang pertama. Titik pertama itu sendiri menjadi acuan dan langsung lolos.

#### Jejak 6. Deret A dan B: titik balik terlambat dikonfirmasi dan gerbang jarak

**Tidak ada fungsi bernama "cek titik balik".** Pengecekannya ada di dua tempat:
- **Kandidat** ditentukan di `update`, pada dua baris ([rep_counter.py:93](../../src/app/rep_counter.py#L93) untuk puncak dan [:105](../../src/app/rep_counter.py#L105) untuk lembah). Bunyinya: selisih sudut dari nilai ekstrem sudah mencapai prominence.
- **Gerbang dan hitung** ada di `_confirm_extreme` ([:112-140](../../src/app/rep_counter.py#L112-L140)): jarak 1,6 detik, cosine 0,70, lalu repetisi bertambah.

Untuk melihat ini langkah demi langkah, dijalankan kelas asli pada deretan sudut buatan (prominence 12°, tanpa smoothing supaya angkanya terbaca). Deretan A: dua squat yang berhenti saat badan di atas.

| i | t (detik) | sudut | selisih dari ekstrem | arah | ekstrem | kejadian |
|---|---|---|---|---|---|---|
| 0 | 0,0 | 170 | - | naik | 170 | awal: arah dianggap naik |
| 2 | 1,0 | 160 | 170 − 160 = 10 (< 12) | naik | 170 | belum |
| 3 | 1,5 | 150 | 170 − 150 = 20 (≥ 12) | turun | 150 | kandidat puncak, dikonfirmasi, **belum dihitung** (belum ada lembah) |
| 7 | 3,5 | 98 | 98 ≤ 100 | turun | 98 | ekstrem lembah ikut turun |
| 8 | 4,0 | 100 | 100 − 98 = 2 (< 12) | turun | 98 | belum |
| 9 | 4,5 | 112 | 112 − 98 = 14 (≥ 12) | naik | 112 | kandidat lembah, dikonfirmasi |
| 13 | 6,5 | 172 | 172 ≥ 168 | naik | 172 | ekstrem puncak ikut naik |
| 15 | 7,5 | 155 | 172 − 155 = 17 (≥ 12) | turun | 155 | puncak dikonfirmasi, **repetisi 1** |
| 20 | 10,0 | 118 | 118 − 100 = 18 (≥ 12) | naik | 118 | lembah dikonfirmasi |
| 22 | 11,0 | 170 | 170 ≥ 145 | naik | 170 | deretan habis: puncak ini belum sempat dikonfirmasi |

Dari tabel itu terlihat tiga hal:
- Titik balik **terlambat dikonfirmasi** (puncak sebenarnya di 6,5 detik tetapi baru dikonfirmasi di 7,5 detik), karena sistem menunggu sudut bergerak 12° menjauh.
- Dua squat hanya menghasilkan hitungan **1**: puncak pertama tidak dihitung (belum ada lembah) dan puncak terakhir belum dikonfirmasi. Itulah asal "kurang satu".
- Bila ditambah dua angka `168, 150` di akhir (deretan A2), puncak terakhir terkonfirmasi di 12,0 detik dan hitungan menjadi **2**.

Deretan B menunjukkan gerbang jarak. Ada gerakan goyang 15° tepat setelah puncak. Dengan jarak 1,6 detik hitungannya 1 (puncak di 4,5 detik ditolak karena baru 1,0 detik dari puncak di 3,5 detik). Dengan gerbang jarak dimatikan hitungannya jadi 2.

#### Jejak 7. Penjelasan MAE sama dengan rumus buku

**Ya, sama.** Ini MAE ternormalisasi (dibagi hitungan sebenarnya) yang mengacu ke Hsu et al. (buku [buku hlm 21](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=30)), bukan MAE biasa dalam satuan repetisi. Padanannya:

| Rumus (12) | Arti | Di kode |
|---|---|---|
| n | jumlah video pengujian (27 per latihan) | jumlah baris `baris` |
| Ĉᵢ | hitungan sistem pada video ke-i | `b["sistem"]` |
| Cᵢ | hitungan sebenarnya pada video ke-i | `b["sebenarnya"]` |
| \|Ĉᵢ − Cᵢ\| / Cᵢ | kesalahan relatif satu video | `abs(sistem − sebenarnya) / sebenarnya` |
| (1/n) Σ | rata-rata semua video latihan itu | `np.mean(err)` |

Kalimat lisan yang lebih rapat dengan rumus: "Untuk tiap video kami hitung selisih mutlak hitungan sistem dan hitungan sebenarnya lalu membaginya dengan hitungan sebenarnya. MAE adalah rata-rata angka itu untuk semua video satu latihan."

#### Jejak 8. FFT, Hsu, dan penguji yang kritis

**Gapapa, dan itu jangkar yang benar.** Anda sudah menemukan jangkarnya sendiri: **Rumusan Masalah 3 ([buku hlm 2](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=11))** menanyakan: "Apakah perubahan joint angle secara temporal mampu menghitung jumlah repetisi secara akurat jika dibandingkan dengan hitungan manual menggunakan metrik MAE?" Pertanyaan itu sudah menetapkan metodenya. FFT adalah pendekatan lain di luar pertanyaan tersebut. Pengujian kita (Tabel 4.7 dan 4.10) menjawab pertanyaan itu, dan Kesimpulan 3 ([buku hlm 66](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=75)) menuliskannya.

Tiga penyesuaian kata, karena penguji bisa membaca Hsu sendiri:
1. **Hsu sebagai "dasar", bukan "bukti".** Buku memakai Hsu sebagai dasar bahwa data skeleton dapat dipakai menghitung repetisi ([buku hlm 17](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=26)). Apakah perubahan joint angle cukup akurat di data kita adalah pertanyaan kita sendiri, dan itu dijawab pengujian kita.
2. **"Pilihan rancangan", bukan "metode baru".** Deteksi puncak dan lembah itu teknik umum, dan Hsu sendiri menyebutnya. Jangan klaim kebaruan.
3. **"Menunjukkan dapat dipakai", bukan "membuktikan".** Sebutkan batasnya: parameter dipilih dan dievaluasi pada video yang sama ([buku hlm 56](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=65)), MAE aplikasi pada orang baru 0,148 dan 0,137, dan hitungan kurang satu pada 14 dari 19 video.

**Yang harus Anda siapkan:** penguji kritis bisa mengutip Hsu (hal 2 di artikelnya, kutipan ada di berkas pertanyaan sulit (C4)): deteksi puncak lebih peka terhadap noise, sedangkan metode frekuensi lebih tahan noise dengan parameter lebih sedikit. Buku sendiri menulis di [buku hlm 26](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=35) bahwa metode Hsu "tahan terhadap noise". Jangan membantahnya, akui dan beri jawaban terbatas. Kalimat lisan yang disarankan:

> Rumusan masalah ketiga kami memang menanyakan apakah perubahan joint angle secara temporal dapat menghitung repetisi. Karena itu kami menguji metode puncak dan lembah dari satu sudut utama. Hsu et al. memakai FFT yang menurut mereka lebih tahan noise dan bisa bekerja pada berbagai sudut pandang. Di aplikasi kami jenis latihan dan sudut utamanya sudah ditentukan dan kami butuh batas tiap siklus untuk peringatan per siklus. Noise kami tangani dengan rata-rata bergerak dan prominence dan jarak minimum. Kami tidak menguji FFT dan tidak mengklaim metode kami lebih baik.

Pertanyaan lanjutan yang mungkin dari penguji kritis, dengan jawaban pendeknya (dimasukkan juga ke C4):
- **"Kenapa tidak membandingkan dengan FFT?"** Rumusan masalah kami hanya tentang perubahan joint angle. FFT tidak diuji dan menjadi pengembangan.
- **"Hitungan kurang satu di 14 dari 19 video, apakah layak?"** Hal itu tercatat sebagai keterbatasan ([buku hlm 68](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=77)) dan saran 4 ([buku hlm 69](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=78)). Modul repetisi terpisah dari klasifikasi sehingga penilaian postur tidak terpengaruh.
- **"MAE Anda dibanding Hsu 0,06?"** Data dan metodenya berbeda, jadi tidak dibandingkan langsung.
- **"Cosine pernah menolak?"** Pada 81 video tidak pernah. Kami tidak mengklaim gerbang itu memperbaiki hitungan.

**Alasan "karena data kita sudah berlabel" sebaiknya jangan dipakai.** Anda sendiri sudah menangkap sebabnya: penghitung kita tidak memakai label saat berjalan. Label hanya dipakai untuk melatih klasifikasi dan sebagai pembanding hitungan (hitungan sebenarnya untuk MAE). Metode Hsu juga tanpa label, dan buku menulis itu ([buku hlm 25](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=34): repetisi jarang diteliti karena butuh anotasi temporal, jadi Hsu mencari pendekatan tanpa itu). Penguji bisa menjawab: "FFT juga tidak butuh label, jadi apa bedanya?"

Intuisi Anda ada benarnya kalau dipindah ke hal yang tepat: Hsu mencari pola berulang tanpa tahu jenis latihan, sendi, atau sudut pandang. Di aplikasi kita semua itu sudah diketahui, sehingga kita tidak perlu "mencari" pola. Kalimat lisan yang disarankan:

> Metode Hsu et al. dirancang untuk menghitung repetisi tanpa tahu jenis latihan atau sendinya, jadi ia mencari pola berulang dari seluruh sinyal. Di aplikasi kami jenis latihan sudah dipilih pengguna dan sudut utamanya sudah ditentukan, jadi kami cukup membaca puncak dan lembah dari satu sudut. Cara ini juga memberi batas tiap siklus untuk peringatan per siklus. Kami tidak menguji FFT dan tidak mengklaim hasilnya lebih baik atau lebih buruk.

#### Jejak 9. Kode lawan buku

Diperiksa langsung dari berkas, bukan dari ingatan:

| Yang diperiksa | Hasil |
|---|---|
| Kode L2.3 di Lampiran 2 ([buku hlm 74–75](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=83)) lawan `rep_counter.py` | semua baris kode yang tercetak di buku identik dengan berkas: `_cosine_similarity` 10 dari 10, bagian arah dan prominence 10 baris, `_confirm_extreme` 15 baris |
| Baris yang tidak tercetak di buku | hanya yang diganti "..." di buku: tiga baris `_extreme_value`, `_extreme_time`, `_extreme_feature_vector` (di empat tempat, 12 baris) dan di `_confirm_extreme` baris pencatat waktu serta pemilihan acuan (8 baris) |
| Komentar dan docstring | berbeda (komentar di buku lebih pendek, komentar di berkas dirapikan 17 Nov) |
| Logika sejak dokumen final | tidak berubah. Commit terakhir berkas ini 29 Sep, dan struktur kode (AST) tanpa komentar identik dengan versi commit |
| Gambar 3.4 | urutannya sama: sudut utama → rata-rata 5 → arah dan ekstrem → prominence → jarak → cosine → konfirmasi → puncak? → lembah tersimpan / lembah sudah ada? → +1 → kirim hasil |
| Kalimat [buku hlm 39–41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=48) dan Tabel 3.6 | semua sesuai (sudut utama, kiri-kanan, 5 frame, 12/12/14°, 1,6 detik, 0,70, aturan puncak setelah lembah) |

Beberapa hal dikerjakan kode tetapi tidak ditulis buku. Ini bukan pertentangan, jawab sebagai fakta kode:
- Sudut kosong diganti sudut valid terakhir.
- Arah awal dianggap naik.
- Kandidat yang ditolak tetap membalik arah dan memulai ulang ekstrem.
- Jarak diukur dari waktu konfirmasi, bukan waktu puncak sebenarnya.
- Cosine yang kurang dari 3 sudut terisi tidak menolak.
- `_seen_valley` tidak pernah direset.
- Acuan pertama langsung lolos.

### Tanya-jawab B3

| # Pertanyaan | Jawaban lisan | Bukti kode | Bukti buku |
|---|---|---|---|
| **B3.1** Apa yang dikerjakan modul repetisi dan kenapa terpisah dari klasifikasi? | Modul ini menghitung repetisi dari perubahan satu sudut utama dari waktu ke waktu. Ia berjalan terpisah dari klasifikasi sehingga tidak memakai hasil Random Forest. Window yang tidak diprediksi tidak mengganggu hitungan. | [landmark_pipeline.py:163](../../client_pipeline/webapp/backend/landmark_pipeline.py#L163), [:172-175](../../client_pipeline/webapp/backend/landmark_pipeline.py#L172-L175) | [buku hlm 39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=48) ("berjalan terpisah ... tanpa bergantung pada hasil klasifikasi"); [buku hlm 18](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=27) |
| **B3.2** Apa itu sudut utama dan kenapa berbeda tiap latihan? | Sudut utama adalah satu sudut yang dipantau untuk menghitung repetisi. Squat memakai sudut lutut dan bench press memakai sudut siku dan deadlift memakai sudut pinggul. Alasan memilih ketiganya tidak tertulis di buku. | [joint_angles.py:76-81](../../src/features/joint_angles.py#L76-L81) | [buku hlm 39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=48); Tabel 3.6 [buku hlm 41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50); alasan **tidak ada di buku** |
| **B3.3** Bagaimana sudut kiri dan kanan digabung? | Kalau kedua sisi terbaca jelas, sistem mengambil rata-ratanya. Kalau hanya satu sisi yang terbaca, sistem memakai sisi itu. Kalau keduanya tidak terbaca, nilainya kosong. | [joint_angles.py:153-175](../../src/features/joint_angles.py#L153-L175) | [buku hlm 39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=48) |
| **B3.4** Apa yang terjadi bila sudut utama kosong? | Penghitung memakai sudut valid terakhir sehingga garis sudutnya mendatar sementara. Kalau belum pernah ada sudut valid, frame itu dilewati. Buku tidak membahas hal ini. | [rep_counter.py:68-75](../../src/app/rep_counter.py#L68-L75) | **tidak ada di buku** (fakta kode) |
| **B3.5** Apa itu rata-rata bergerak 5 frame dan buat apa? | Tiap sudut dirata-rata dengan empat sudut sebelumnya supaya perubahan kecil antar frame tidak dianggap gerakan. Smoothing hanya dipakai di modul repetisi dan tidak dipakai untuk fitur Random Forest. Alasan memilih lima frame tidak tertulis di buku. | [rep_counter.py:59-63](../../src/app/rep_counter.py#L59-L63), [:77](../../src/app/rep_counter.py#L77) | [buku hlm 39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=48) ("mengurangi perubahan kecil antar-frame"); [buku hlm 41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50); Tabel 3.6; alasan angka 5 **tidak ada di buku** |
| **B3.6** Apa itu puncak dan lembah dan bagaimana arah ditentukan? | Puncak adalah sudut terbesar dalam satu gerak naik dan lembah adalah sudut terkecil dalam satu gerak turun. Sistem mencatat nilai ekstrem selama sudut bergerak searah. Begitu sudut berbalik arah sebesar prominence, titik itu menjadi kandidat. | [rep_counter.py:79-110](../../src/app/rep_counter.py#L79-L110) | [buku hlm 39–40](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=48); Kode L2.3 [buku hlm 74](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=83) |
| **B3.7** Apa itu prominence dan kenapa 12, 12, dan 14 derajat? | Prominence adalah batas minimum perubahan sudut dari titik ekstrem sebelum sebuah titik balik dianggap sah. Nilainya 12 derajat untuk squat dan bench press dan 14 derajat untuk deadlift. Repetisi yang perubahan sudutnya lebih kecil dari itu tidak terhitung. Nilai dipilih dari tiga set parameter karena Set 3 memberi MAE terkecil. Pemilihan dan evaluasinya memakai video yang sama sehingga belum independen. | [rep_counter.py:22-26](../../src/app/rep_counter.py#L22-L26), [:93](../../src/app/rep_counter.py#L93), [:105](../../src/app/rep_counter.py#L105) | [buku hlm 40–41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=49); Tabel 3.6; Tabel 4.7 [buku hlm 56](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=65) ("video yang sama") |
| **B3.8** Apa itu jarak minimum 1,6 detik dan apa efeknya? | Dua titik balik sejenis harus berjarak minimal 1,6 detik. Kandidat yang terlalu dekat dibuang sebagai gangguan. Repetisi yang lebih cepat dari satu per 1,6 detik tidak akan terhitung semua. Nilai 1,6 detik dipilih bersama prominence lewat tiga set dan tidak diuji terpisah. | [rep_counter.py:113-119](../../src/app/rep_counter.py#L113-L119) | [buku hlm 40–41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=49); Tabel 3.6; Kode L2.3 [buku hlm 75](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=84); Tabel 4.7 [buku hlm 56](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=65) |
| **B3.9** Apa itu cosine similarity dan buat apa di sini? | Cosine similarity mengukur seberapa searah dua deretan angka. Di sini deretan angkanya adalah 11 sudut pada kandidat titik balik dan pada titik balik sejenis yang pertama. Kandidat dengan kemiripan di bawah 0,70 ditolak karena polanya dianggap berbeda. | [rep_counter.py:5-15](../../src/app/rep_counter.py#L5-L15), [:121-134](../../src/app/rep_counter.py#L121-L134) | Persamaan 4 [buku hlm 18](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=27); [buku hlm 40–41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=49); Kode L2.3 [buku hlm 74](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=83) |
| **B3.10** Kandidat dibandingkan dengan apa? | Titik balik sejenis yang pertama dikonfirmasi menjadi acuan dan langsung lolos. Titik berikutnya dibandingkan dengan acuan itu. Puncak dan lembah punya acuan masing-masing. | [rep_counter.py:122-130](../../src/app/rep_counter.py#L122-L130) | [buku hlm 40](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=49) ("titik ekstrem sejenis pertama yang telah dikonfirmasi pada sesi tersebut") |
| **B3.11** Apakah gerbang cosine pernah menolak? | Pada 81 video data tuning gerbang cosine tidak pernah menolak satu pun kandidat. Hitungan juga sama persis bila gerbang dimatikan. Kemiripan tipikalnya sekitar 0,99 sehingga gerbang ini praktis tidak berpengaruh di data kami. Kami tidak mengklaim gerbang ini memperbaiki hitungan. Gerbang tetap ada karena bagian rancangan yang merujuk Hsu et al. dan ambang lain belum kami coba. | [rep_counter.py:131-134](../../src/app/rep_counter.py#L131-L134) | gerbang ada di [buku hlm 40](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=49); efeknya **tidak ada di buku** (hitungan tambahan) |
| **B3.12** Kapan sebuah repetisi dihitung? | Repetisi dihitung saat sebuah puncak dikonfirmasi dan sebelumnya sudah ada lembah yang dikonfirmasi. Puncak sebelum lembah pertama tidak dihitung. Hitungan dikirim ke browser di setiap balasan. | [rep_counter.py:136-140](../../src/app/rep_counter.py#L136-L140); [landmark_pipeline.py:197](../../client_pipeline/webapp/backend/landmark_pipeline.py#L197) | [buku hlm 40](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=49); [buku hlm 18](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=27) ("titik maksimum sesudah melewati titik minimum"); Kode L2.3 [buku hlm 75](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=84) |
| **B3.13** Apakah bendera "lembah sudah terlihat" direset tiap repetisi? | Tidak. Bendera itu menyala sekali pada lembah pertama lalu tidak dimatikan lagi. Karena arah selalu bergantian, setiap puncak tetap didahului pencarian lembah. | [rep_counter.py:55](../../src/app/rep_counter.py#L55), [:136-140](../../src/app/rep_counter.py#L136-L140) | Kode L2.3 [buku hlm 75](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=84) (baris yang sama); perilaku tidak direset **tidak ditulis di teks buku** |
| **B3.14** Apa yang terjadi bila kandidat ditolak (jarak atau cosine)? | Kandidat itu tidak dihitung. Arah pencarian tetap berbalik dan nilai ekstrem dimulai lagi dari sudut saat itu. Pada alur buku kandidat yang ditolak kembali ke langkah menerima sudut berikutnya. | [rep_counter.py:93-98](../../src/app/rep_counter.py#L93-L98), [:105-110](../../src/app/rep_counter.py#L105-L110), [:114-115](../../src/app/rep_counter.py#L114-L115) | Gambar 3.4 [buku hlm 40](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=49) (jalur "Tidak"); pembalikan arah **tidak ada di buku** (fakta kode) |
| **B3.15** Kenapa hitungan di pengujian orang baru sering kurang satu? | Puncak baru dikonfirmasi setelah sudut turun sebesar prominence dari puncak itu. Kalau set berakhir saat badan masih di atas, puncak terakhir tidak sempat dikonfirmasi. Karena itu hitungan sering kurang satu dan ini tercatat sebagai keterbatasan dan saran pengembangan. | [rep_counter.py:93](../../src/app/rep_counter.py#L93), [:105](../../src/app/rep_counter.py#L105) | Tabel 4.10 [buku hlm 59](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=68) (14 dari 19 dan 13 dari 19); Tabel 4.13 butir 3 [buku hlm 65](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=74); [buku hlm 68](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=77) (keterbatasan 4); [buku hlm 69](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=78) (saran 4) |
| **B3.16** Kenapa pada video contoh hitungan sistem berbeda dari label (squat 4 lawan 5, bench 10 lawan 7, deadlift 8 lawan 6)? | Hitungan label adalah jumlah segmen konsentrik per video. Pada squat contoh segmen pertama berada sebelum ada lembah sehingga sistem tidak dapat menghitungnya. Pada bench dan deadlift contoh gerakan di luar bagian berlabel ikut terhitung karena seluruh video dihitung dari detik nol. | [B1_repetisi.py:7-9](../../docs/pengujian/B1_repetisi/B1_repetisi.py#L7-L9), [:86-92](../../docs/pengujian/B1_repetisi/B1_repetisi.py#L86-L92); [rep_counter.py:136-140](../../src/app/rep_counter.py#L136-L140) | [buku hlm 56](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=65) (hitungan sebenarnya dari label fase); protokol seluruh video dan analisis ini **tidak ada di buku** (hitungan tambahan pada tiga video) |
| **B3.17** Bagaimana hitungan sebenarnya ditentukan pada pengujian? | Hitungan sebenarnya dihitung dari label fase yang dibuat dan dikoreksi manual. Yang dihitung adalah jumlah segmen konsentrik pada kolom fase tiap video. | [B1_repetisi.py:86-92](../../docs/pengujian/B1_repetisi/B1_repetisi.py#L86-L92) | [buku hlm 56](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=65) ("label fase gerakan ... dikoreksi secara manual"); istilah segmen konsentrik **tidak ada di buku** (fakta skrip) |
| **B3.18** Apa itu MAE (Persamaan 12) dan bagaimana membacanya? | MAE adalah rata-rata selisih mutlak hitungan sistem dan hitungan sebenarnya yang dibagi hitungan sebenarnya pada tiap video. Semakin kecil nilainya semakin baik. Contohnya sebenarnya 5 dan sistem 4 memberi 0,2. | [B1_repetisi.py:168-169](../../docs/pengujian/B1_repetisi/B1_repetisi.py#L168-L169) | Persamaan 12 [buku hlm 21](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=30) (mengacu Hsu et al. 2024) |
| **B3.19** Berapa MAE-nya dan set mana yang dipakai? | Set 3 dipakai karena MAE-nya terkecil pada ketiga latihan yaitu 0,2204 untuk squat dan 0,1834 untuk bench press dan 0,1654 untuk deadlift. Pemilihan dan evaluasinya memakai video yang sama sehingga belum independen. Pada orang di luar data pelatihan MAE aplikasi 0,148 pada v1 dan 0,137 pada v2. Kedua kelompok angka tidak dibandingkan langsung karena cara menentukan hitungan sebenarnya berbeda. | [B1_repetisi.py:43-47](../../docs/pengujian/B1_repetisi/B1_repetisi.py#L43-L47) | Tabel 4.7 [buku hlm 56](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=65); Tabel 4.10 [buku hlm 59](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=68); [buku hlm 66–67](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=75) (kesimpulan 3 dan 5) |
| **B3.20** Apakah MAE kalian sebanding dengan MAE Hsu et al. (0,06)? | Tidak. Hsu et al. memakai data dan metode yang berbeda yaitu analisis frekuensi. Karena itu kami tidak membandingkan angkanya langsung. | - | [buku hlm 25](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=34) (MAE 0.06 dan OBOA 0.94 milik Hsu); [buku hlm 26](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=35) |
| **B3.21** Kenapa tidak memakai FFT seperti Hsu et al.? | Kami perlu tahu kapan tiap siklus selesai supaya peringatan muncul setelah repetisi itu. FFT memberi frekuensi rata-rata sehingga batas tiap siklus tidak diketahui. Karena itu kami memakai puncak dan lembah dari sudut sendi. FFT tidak kami uji dan kami tidak mengklaim hasilnya lebih baik atau lebih buruk. | [rep_counter.py:79-110](../../src/app/rep_counter.py#L79-L110) | [buku hlm 26](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=35) (Hsu memakai FFT, proyek memakai perubahan joint angle); [buku hlm 25](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=34); alasan **tidak tertulis di buku** (dari diskusi kami) |
| **B3.22** Apa bedanya jumlah repetisi dan jumlah siklus? | Keduanya berjalan terpisah dan memakai parameter yang sebagian berbeda. Repetisi dihitung dari puncak dan lembah dengan prominence 12 sampai 14 derajat. Siklus ditutup saat arah sudut berbalik sebesar 8 derajat. Karena itu jumlah siklus bisa berbeda dari jumlah repetisi. | [rep_counter.py](../../src/app/rep_counter.py) lawan [landmark_pipeline.py:60-93](../../client_pipeline/webapp/backend/landmark_pipeline.py#L60-L93) | [buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52) ("dapat berbeda dengan jumlah repetisi karena kedua modul berjalan secara terpisah"); Tabel 3.7 |
| **B3.23** Apa yang terjadi selama hitung mundur? | Selama hitung mundur penghitung tidak dipanggil sehingga hitungannya tetap nol. Penghitung mulai bekerja saat hitung mundur selesai. Lima detik adalah nilai bawaan yang bisa diubah di Pengaturan. | [landmark_pipeline.py:134-137](../../client_pipeline/webapp/backend/landmark_pipeline.py#L134-L137), [:161-163](../../client_pipeline/webapp/backend/landmark_pipeline.py#L161-L163) | [buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52) (hitung mundur diatur di Pengaturan); perilaku tidak dihitung **tidak ada di buku** (fakta kode) |
| **B3.24** Acuan cosine berubah makin lama atau ikut yang pertama? Dan kalau acuan pertama salah? | Ikut yang pertama terus. Acuan hanya diisi satu kali dan tidak pernah diganti dalam satu sesi. Kalau acuan pertama salah tidak ada mekanisme koreksi dan itu keterbatasan rancangan. Pada 81 video tidak ada kandidat yang ditolak oleh gerbang ini. | [rep_counter.py:122-134](../../src/app/rep_counter.py#L122-L134) | [buku hlm 40](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=49) ("titik ekstrem sejenis pertama"); efeknya **tidak ada di buku** (hitungan tambahan, lihat Jejak 5) |
| **B3.25** Di kode mana titik balik dicek? | Tidak ada fungsi bernama cek titik balik. Pengecekannya ada di dua baris pada fungsi update. Satu untuk puncak dan satu untuk lembah. Syaratnya selisih dari nilai ekstrem sudah mencapai prominence. | [rep_counter.py:93](../../src/app/rep_counter.py#L93), [:105](../../src/app/rep_counter.py#L105) | [buku hlm 40](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=49); Kode L2.3 [buku hlm 74](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=83) |
| **B3.26** Kenapa nilai ekstrem terus diperbarui, dan kenapa puncaknya 171,9 bukan 158,7? | Sudut berubah sedikit demi sedikit tiap frame. Nilai ekstrem adalah ingatan sudut tertinggi atau terendah sejauh ini. Puncak adalah isi ingatan itu tepat sebelum dikonfirmasi. Sudut yang membuktikan sudah turun cukup jauh hanya penanda. | [rep_counter.py:88-98](../../src/app/rep_counter.py#L88-L98) | Kode L2.3 [buku hlm 74](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=83) (baris yang sama); penjelasan peran ingatan **tidak ada di buku** (fakta kode) |
| **B3.27** Apakah lembah juga diambil dari nilai ekstrem, dan apa yang disimpan setelah titik balik sah? | Ya. Variabelnya sama dengan arah berlawanan. Setelah konfirmasi yang tersisa hanya waktu konfirmasi dan acuan 11 sudut dari titik pertama. Selain itu ada bendera lembah sudah terlihat dan hitungan. | [rep_counter.py:100-110](../../src/app/rep_counter.py#L100-L110), [:112-140](../../src/app/rep_counter.py#L112-L140) | Kode L2.3 [buku hlm 74-75](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=83) |
| **B3.28** Setelah lembah pertama, apakah sistem hanya melihat jenis titik balik? | Ya. Bendera lembah sudah terlihat menyala sekali dan tidak dimatikan lagi. Sesudah itu lembah tidak menambah hitungan dan puncak menambah satu. | [rep_counter.py:136-140](../../src/app/rep_counter.py#L136-L140) | [buku hlm 40](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=49) ("titik puncak berhasil dikonfirmasi dan titik lembah sudah terkonfirmasi lebih dahulu"); Kode L2.3 [buku hlm 75](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=84) |
| **B3.29** Apakah penjelasan MAE sudah sama dengan rumus di buku? | Ya. Untuk tiap video dihitung selisih mutlak hitungan sistem dan hitungan sebenarnya lalu dibagi hitungan sebenarnya. MAE adalah rata-rata angka itu untuk semua video satu latihan. Ini MAE ternormalisasi yang mengacu pada Hsu et al. dan bukan MAE biasa dalam satuan repetisi. | [B1_repetisi.py:168-169](../../docs/pengujian/B1_repetisi/B1_repetisi.py#L168-L169) | Persamaan 12 [buku hlm 21](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=30) |
| **B3.30** (Dosen kritis) Hsu et al. memakai FFT. Kenapa Anda tidak? | Rumusan masalah ketiga menanyakan apakah perubahan joint angle secara temporal dapat menghitung repetisi. Karena itu kami menguji metode puncak dan lembah dari satu sudut utama. Hsu et al. memakai FFT yang menurut mereka lebih tahan noise. Di aplikasi kami jenis latihan dan sudut utamanya sudah ditentukan. Kami tidak menguji FFT dan tidak mengklaim metode kami lebih baik. | [rep_counter.py:79-110](../../src/app/rep_counter.py#L79-L110) | Rumusan masalah 3 [buku hlm 2](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=11); [buku hlm 17](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=26) (Hsu sebagai dasar); [buku hlm 26](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=35) ("tahan terhadap noise"); Kesimpulan 3 [buku hlm 66](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=75) |

### Peta cakupan B3

| Elemen | Pertanyaan |
|---|---|
| Modul repetisi, terpisah dari klasifikasi | B3.1 |
| Sudut utama dan penggabungan kiri-kanan | B3.2, B3.3, B3.4 |
| Rata-rata bergerak 5 frame | B3.5 |
| Puncak, lembah, prominence | B3.6, B3.7 |
| Jarak minimum 1,6 detik | B3.8 |
| Cosine similarity (Persamaan 4) | B3.9, B3.10, B3.11 |
| Aturan hitung dan penolakan kandidat | B3.12, B3.13, B3.14 |
| Hasil dan keterbatasan hitungan | B3.15, B3.16 |
| Cara ukur dan MAE (Persamaan 12) | B3.17, B3.18, B3.19, B3.20 |
| FFT, siklus, hitung mundur | B3.21, B3.22, B3.23 |
| Acuan cosine, ingatan ekstrem, bendera lembah, MAE ternormalisasi, FFT versi dosen kritis | B3.24, B3.25, B3.26, B3.27, B3.28, B3.29, B3.30; Jejak 1 sampai 9 |

### Catatan istilah

| Istilah | Arti |
|---|---|
| Repetisi | Satu kali gerakan naik-turun penuh. Di sistem: puncak yang terkonfirmasi setelah ada lembah. |
| Sudut utama | Satu sudut per latihan yang dipantau: lutut, siku, atau pinggul. |
| Puncak dan lembah | Sudut terbesar dalam satu gerak naik dan sudut terkecil dalam satu gerak turun. |
| Titik balik | Puncak atau lembah yang sudah sah. |
| Kandidat | Titik yang baru berbalik arah dan masih diperiksa gerbang. |
| Prominence | Perubahan sudut minimum dari titik ekstrem sebelum titik balik dianggap sah. |
| Rata-rata bergerak (smoothing) | Mengganti tiap sudut dengan rata-rata 5 sudut terakhir. |
| Cosine similarity | Ukuran kemiripan arah dua deretan angka, dari −1 sampai 1. |
| Acuan (template) | Titik balik sejenis pertama yang dipakai sebagai pembanding cosine. |
| Hitungan sebenarnya (ground truth) | Jumlah repetisi pembanding. Di B1 dari label fase, di E2 dari hitungan manual. |
| MAE | Rata-rata selisih relatif hitungan sistem terhadap hitungan sebenarnya. |
| Segmen konsentrik | Satu bagian berurutan pada label yang berfase naik. |

**Beda live lawan offline** (jawab jujur bila ditanya):
- Pengujian B1 (offline): sudut dari CSV (MediaPipe Python), seluruh video dari detik nol, tanpa hitung mundur. Live: titik dari browser, hitung mundur tidak dihitung, waktu memakai timestamp browser.
- Kelas penghitung yang sama (`OnlineRepCounter`) dipakai di kedua jalur, karena `B1_repetisi.py` mengimpornya.
- Pesan live bisa di bawah 30 per detik ([buku hlm 58](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=67)). Jarak minimum memakai detik nyata, sedangkan rata-rata bergerak memakai 5 pesan, jadi rentang waktunya melebar bila pesan lebih jarang.
- Hasil live dilaporkan di E2 (Tabel 4.9 dan 4.10).

## B4 Evaluasi siklus gerakan

**Posisi:** 3.3.3.4 Modul Evaluasi Siklus Gerakan (Gambar 3.5, Tabel 3.7). Masukannya kelas tiap window (dari B2) dan sudut utama (dari B3). Keluarannya satu hasil per siklus, yang menuju layar (B5). Modul ini hanya ada di aplikasi, tidak ada padanannya di tahap offline atau uji B1.

**Buku:** [buku hlm 41–43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50) (Gambar 3.5 [buku hlm 42](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=51), Tabel 3.7 [buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52)), kelas Tabel 3.1 [buku hlm 29](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=38), Tabel 4.9–4.10 [buku hlm 58–59](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=67), Tabel 4.13 butir 4 [buku hlm 66](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=75), keterbatasan 3 [buku hlm 68](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=77), saran 3 [buku hlm 69](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=78).

**Kode:** [landmark_pipeline.py](../../client_pipeline/webapp/backend/landmark_pipeline.py) (konstanta 25–29, `_majority_class` 32–36, `_phase_gated_seg_class` 39–57, `_update_seg_state` 60–93, pemakaian 177–191) dan [warnings_content.py](../../src/app/warnings_content.py) (`get_warning` 26–31).

### Peta buku → kode (sesuai buku)

| Kalimat buku (hlm) | Kode (file dan baris) |
|---|---|
| "merangkum hasil klasifikasi dari beberapa sliding window menjadi satu hasil evaluasi gerakan" ([buku hlm 41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50)) | [landmark_pipeline.py:177-191](../../client_pipeline/webapp/backend/landmark_pipeline.py#L177-L191) |
| "Setiap hasil klasifikasi window disimpan bersama nilai sudut utama ... setelah Random Forest menghasilkan klasifikasi" ([buku hlm 41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50)) | [:178](../../client_pipeline/webapp/backend/landmark_pipeline.py#L178) |
| "Sistem memantau perubahan arah sudut untuk membentuk satu siklus" ([buku hlm 41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50)) | `_update_seg_state` [:60-93](../../client_pipeline/webapp/backend/landmark_pipeline.py#L60-L93), dipanggil di [:180](../../client_pipeline/webapp/backend/landmark_pipeline.py#L180) |
| "Ketika arah sedang turun maka kenaikan sudut minimal 8° dari nilai terendah ... mengubah arah menjadi naik" ([buku hlm 41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50)) | [:81-93](../../client_pipeline/webapp/backend/landmark_pipeline.py#L81-L93) |
| "Siklus baru ditutup ketika arah sedang naik lalu sudut menurun minimal 8° dari nilai tertinggi dan jarak dari perubahan arah sebelumnya minimal 0,5 detik" ([buku hlm 41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50)) | [:66-80](../../client_pipeline/webapp/backend/landmark_pipeline.py#L66-L80) |
| "Hanya window yang memiliki hasil klasifikasi dan nilai sudut yang dapat digunakan" ([buku hlm 42](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=51)) | [:42](../../client_pipeline/webapp/backend/landmark_pipeline.py#L42) |
| "jumlah minimal tiga window dan memiliki rentang sudut minimal 12° ... 12° ... 14° ... hasil evaluasi siklus dibuat kosong" ([buku hlm 42](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=51)) | [:44-50](../../client_pipeline/webapp/backend/landmark_pipeline.py#L44-L50) |
| "menandai 30% bagian tertinggi dari rentang sudut ... tidak digunakan dalam penentuan kelas siklus" ([buku hlm 42](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=51)) | [:51-53](../../client_pipeline/webapp/backend/landmark_pipeline.py#L51-L53) |
| "memeriksa kembali bahwa jumlah window yang tersisa minimal tiga" ([buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52)) | [:54-55](../../client_pipeline/webapp/backend/landmark_pipeline.py#L54-L55) |
| "majority vote dengan memilih kelas yang paling sering muncul" ([buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52)) | [:56-57](../../client_pipeline/webapp/backend/landmark_pipeline.py#L56-L57), `_majority_class` [:32-36](../../client_pipeline/webapp/backend/landmark_pipeline.py#L32-L36) |
| "data window pada siklus tersebut dikosongkan" ([buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52)) | [:184](../../client_pipeline/webapp/backend/landmark_pipeline.py#L184) |
| "hasil evaluasi yang berisi kelas siklus dan teks peringatan apabila diperlukan ... Hasil siklus tetap dikirim meskipun kelas yang diperoleh kosong" ([buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52)) | [:185-191](../../client_pipeline/webapp/backend/landmark_pipeline.py#L185-L191), [:199](../../client_pipeline/webapp/backend/landmark_pipeline.py#L199), [warnings_content.py:26-31](../../src/app/warnings_content.py#L26-L31) |
| "Jumlah siklus ... dapat berbeda dengan jumlah repetisi karena kedua modul berjalan secara terpisah" ([buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52)) | dua keadaan terpisah: `seg_state` ([:121](../../client_pipeline/webapp/backend/landmark_pipeline.py#L121)) dan `rep_counter` ([:115](../../client_pipeline/webapp/backend/landmark_pipeline.py#L115)) |
| Tabel 3.7: 8°, 0,5 detik, 3 window, 12°/12°/14°, 30%, majority vote ([buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52)) | [:25-29](../../client_pipeline/webapp/backend/landmark_pipeline.py#L25-L29), [:183](../../client_pipeline/webapp/backend/landmark_pipeline.py#L183) |

### Pertanyaan pembuka

**Dosen:** "Bagaimana sistem menilai satu gerakan penuh, padahal klasifikasinya per window?"

> **Lisan:** Sistem menyimpan hasil tiap window bersama sudut utamanya. Satu siklus ditutup saat sudut utama turun minimal 8 derajat dari nilai tertingginya. Pada saat itu window yang terkumpul diperiksa dan window di bagian atas gerakan dibuang. Kelas yang paling sering muncul menjadi kelas siklus. Kalau datanya kurang hasilnya dibuat kosong.

### Alur (mengikuti kotak Gambar 3.5)

1. **Terima hasil klasifikasi dan sudut utama.** Tiap pesan membawa `predicted_class` (None bila window tidak diprediksi) dan `primary` (sudut utama mentah, None bila kosong) ([:155-156](../../client_pipeline/webapp/backend/landmark_pipeline.py#L155-L156), [:172-175](../../client_pipeline/webapp/backend/landmark_pipeline.py#L172-L175)).
2. **Simpan data window:** `self.seg_windows.append((predicted_class, primary))` ([:178](../../client_pipeline/webapp/backend/landmark_pipeline.py#L178)).
3. **Perbarui arah dan sudut ekstrem:** `_update_seg_state(self.seg_state, primary, timestamp_sec)` ([:180](../../client_pipeline/webapp/backend/landmark_pipeline.py#L180)).
4. **Arah sedang naik?** ([:67](../../client_pipeline/webapp/backend/landmark_pipeline.py#L67)).
   - Tidak (turun): **kenaikan ≥ 8° dari nilai terendah?** ([:85](../../client_pipeline/webapp/backend/landmark_pipeline.py#L85)). Ya → arah jadi naik ([:89](../../client_pipeline/webapp/backend/landmark_pipeline.py#L89)). Tidak → window berikutnya.
   - Ya: **penurunan ≥ 8° dari nilai tertinggi?** ([:71](../../client_pipeline/webapp/backend/landmark_pipeline.py#L71)). Tidak → window berikutnya. Ya → **jarak perubahan arah sebelumnya ≥ 0,5 detik?** ([:73-77](../../client_pipeline/webapp/backend/landmark_pipeline.py#L73-L77)). Tidak → window berikutnya. Ya → **tutup siklus** ([:78-80](../../client_pipeline/webapp/backend/landmark_pipeline.py#L78-L80)).
5. **Window valid ≥ 3?** ([:42-45](../../client_pipeline/webapp/backend/landmark_pipeline.py#L42-L45)). Tidak → hasil kosong.
6. **Rentang sudut sesuai batas (12° / 12° / 14°)?** ([:46-50](../../client_pipeline/webapp/backend/landmark_pipeline.py#L46-L50)). Tidak → hasil kosong.
7. **Buang window pada 30% rentang tertinggi** ([:51-53](../../client_pipeline/webapp/backend/landmark_pipeline.py#L51-L53)).
8. **Window tersisa ≥ 3?** ([:54-55](../../client_pipeline/webapp/backend/landmark_pipeline.py#L54-L55)). Tidak → hasil kosong.
9. **Majority vote, tentukan kelas siklus** ([:56-57](../../client_pipeline/webapp/backend/landmark_pipeline.py#L56-L57)).
10. **Kosongkan data siklus:** `self.seg_windows = []` ([:184](../../client_pipeline/webapp/backend/landmark_pipeline.py#L184)).
11. **Bentuk hasil dan peringatan (jika ada):** `get_warning(seg_class)` ([:185-191](../../client_pipeline/webapp/backend/landmark_pipeline.py#L185-L191)).
12. **Kirim hasil ke client:** `cycle_result` dalam balasan ([:199](../../client_pipeline/webapp/backend/landmark_pipeline.py#L199)), lalu window berikutnya.

### Masuk dan keluar (contoh nyata)

Contoh: `squat_correct_p1_left45` (467 frame) lewat pipeline server resmi, hitung mundur 0. **Masuk:** 467 pesan, masing-masing dengan kelas window (setelah pesan ke-15) dan sudut utama. **Keluar:** 6 hasil siklus.

| No | Ditutup (detik) | Window terkumpul | Berkelas dan bersudut | Rentang sudut | Tersisa setelah buang 30% | Suara kelas penuh | Hasil |
|---|---|---|---|---|---|---|---|
| 1 | 0,13 | 5 | 0 | - | 0 | - | kosong (X) |
| 2 | 2,30 | 65 | 56 | 98–172 | 23 | correct_eccentric 19; correct_concentric 4 | squat_correct_eccentric |
| 3 | 5,27 | 89 | 89 | 99–171 | 56 | correct_eccentric 44; correct_concentric 12 | squat_correct_eccentric |
| 4 | 8,70 | 103 | 103 | 98–170 | 59 | correct_eccentric 50; correct_concentric 9 | squat_correct_eccentric |
| 5 | 11,77 | 92 | 92 | 94–175 | 61 | correct_eccentric 49; correct_concentric 12 | squat_correct_eccentric |
| 6 | 15,27 | 105 | 105 | 94–176 | 64 | correct_eccentric 47; correct_concentric 17 | squat_correct_eccentric |

Catatan:
- Siklus 1 hanya 5 pesan: buffer baru penuh di pesan ke-15, jadi belum ada window berkelas dan hasilnya kosong.
- Siklus 2 sampai 6 ditutup 0,23 sampai 0,61 detik setelah puncak, yaitu saat sudut sudah turun 8°.
- Pemenang selalu berfase eksentrik karena sebagian besar window yang tersisa terbaca eksentrik. Di layar fase dibuang dan hanya nama postur yang tampil (B5).
- Enam siklus lawan empat repetisi: siklus pertama tidak dihitung sebagai repetisi, dan modul siklus lebih peka (8° dan 0,5 detik).

### Kode inti 1: menutup siklus

([landmark_pipeline.py:60-93](../../client_pipeline/webapp/backend/landmark_pipeline.py#L60-L93))

**Tujuan (untuk proyek ini):** menentukan kapan satu siklus gerakan selesai, supaya kelas dan peringatan muncul tepat setelah satu gerakan. Penentuannya dari perubahan arah sudut utama mentah, dengan ambang 8° dan jarak 0,5 detik.

```python
def _update_seg_state(seg_state, a, t):
    if a is None:
        return False
    if seg_state["extreme_val"] is None:
        seg_state["extreme_val"], seg_state["direction"] = a, "up"
        return False
    # arah naik: siklus ditutup bila sudut turun 8 derajat dari nilai tertinggi
    if seg_state["direction"] == "up":
        if a >= seg_state["extreme_val"]:
            seg_state["extreme_val"] = a
            return False
        if seg_state["extreme_val"] - a < SEG_HYSTERESIS_DEG:
            return False
        too_soon = (seg_state["last_confirm_t"] is not None
                    and (t - seg_state["last_confirm_t"]) < SEG_MIN_SEC)
        seg_state["extreme_val"] = a
        if too_soon:
            return False
        seg_state["direction"] = "down"
        seg_state["last_confirm_t"] = t
        return True
    else:
        if a <= seg_state["extreme_val"]:
            seg_state["extreme_val"] = a
            return False
        if a - seg_state["extreme_val"] < SEG_HYSTERESIS_DEG:
            return False
        too_soon = (seg_state["last_confirm_t"] is not None
                    and (t - seg_state["last_confirm_t"]) < SEG_MIN_SEC)
        seg_state["direction"] = "up"
        seg_state["extreme_val"] = a
        if not too_soon:
            seg_state["last_confirm_t"] = t
        return False
```

**Urutan baca:**
1. `a is None`: sudut kosong, frame ini dilewati.
2. `extreme_val is None`: sudut pertama; arah awal dianggap naik.
3. Arah naik: sudut ≥ ingatan → ingatan naik. Turun kurang dari 8° → tunggu. Turun ≥ 8° → periksa `too_soon` (jarak dari `last_confirm_t` kurang dari 0,5 detik).
4. Bila tidak `too_soon`: arah jadi turun, waktu dicatat, dan fungsi mengembalikan `True` = **siklus ditutup**. Bila `too_soon`: tidak ditutup, arah tetap naik, ingatan dimulai ulang dari sudut saat itu.
5. Arah turun bekerja kembali: sudut ≤ ingatan → ingatan turun. Naik ≥ 8° → arah jadi naik. Fungsi selalu mengembalikan `False`, karena siklus hanya ditutup saat arah naik berbalik turun (di puncak).

### Kode inti 2: memeriksa window dan memilih kelas

([landmark_pipeline.py:32-36](../../client_pipeline/webapp/backend/landmark_pipeline.py#L32-L36) dan [:39-57](../../client_pipeline/webapp/backend/landmark_pipeline.py#L39-L57))

**Tujuan:** merangkum puluhan hasil window dalam satu siklus menjadi satu kelas. Window yang tidak bisa dipakai dan window di bagian atas gerakan (postur sulit dibedakan) dibuang, lalu diambil kelas yang paling sering muncul.

```python
def _majority_class(preds):
    non_none = [p for p in preds if p is not None]
    if not non_none:
        return None
    return Counter(non_none).most_common(1)[0][0]

def _phase_gated_seg_class(seg_windows, min_amplitude_deg):
    # rentang sudut minimal satu siklus = prominence repetisi (12, 12, 14 derajat; Tabel 3.7)
    # hanya window yang punya kelas dan sudut utama
    pairs = [(c, a) for (c, a) in seg_windows if c is not None and a is not None]
    # minimal 3 window
    if len(pairs) < MIN_SEG_WINDOWS:
        return None
    angles = [a for (_, a) in pairs]
    # rentang sudut siklus
    lo, hi = min(angles), max(angles)
    if hi - lo < min_amplitude_deg:
        return None
    # buang 30% bagian tertinggi rentang sudut (tubuh hampir tegak)
    cut = lo + (hi - lo) * (1.0 - PHASE_GATE_TOP_FRAC)
    kept = [c for (c, a) in pairs if a <= cut]
    if len(kept) < MIN_SEG_WINDOWS:
        return None
    # majority vote dari window yang tersisa
    return _majority_class(kept)
```

**Urutan baca:**
1. `pairs`: hanya window yang punya kelas **dan** sudut.
2. Kurang dari 3 → `None` (hasil kosong).
3. `lo`, `hi`: sudut terendah dan tertinggi. Rentang `hi - lo` kurang dari batas (12 atau 14) → `None`.
4. `cut = lo + (hi - lo) * 0.7`: batas 70% rentang. `kept`: window dengan sudut ≤ `cut`. Window di atas `cut` (30% teratas) dibuang.
5. Sisa kurang dari 3 → `None`.
6. `_majority_class(kept)`: hitung tiap kelas, ambil yang terbanyak. Yang pertama muncul menang bila seri.

### Kode inti 3: menyambungkan semuanya

([landmark_pipeline.py:177-191](../../client_pipeline/webapp/backend/landmark_pipeline.py#L177-L191))

**Tujuan:** menyimpan tiap window, menutup siklus, menghitung kelasnya, mengosongkan data, membuat peringatan, dan mengirim hasilnya (juga bila kosong).

```python
# simpan hasil window bersama sudut utama
self.seg_windows.append((predicted_class, primary))
# siklus ditutup bila arah sudut berbalik
seg_done = _update_seg_state(self.seg_state, primary, timestamp_sec)
if seg_done:
    # kelas siklus: majority vote dari window yang lolos
    seg_class = _phase_gated_seg_class(self.seg_windows, self.rep_counter.min_prominence_deg)
    self.seg_windows = []
    warning = get_warning(seg_class)
    cycle_result = {
        "rep_no": len(self.session_log) + 1,
        "class": seg_class,
        "warning": warning,
    }
    self.session_log.append(cycle_result)
```

**Urutan baca:**
1. Tiap pesan menambah satu tuple (kelas, sudut) ke `seg_windows`, termasuk window yang kelasnya `None`.
2. `seg_done` adalah `True` hanya saat siklus ditutup.
3. Saat ditutup: kelas dihitung (batas rentang diambil dari `rep_counter.min_prominence_deg`), daftar dikosongkan, dan peringatan dibuat dari kelas itu.
4. `cycle_result` selalu dibuat walau kelasnya `None`. `rep_no` adalah nomor **siklus** (bukan repetisi). Hasilnya masuk ke balasan ke browser.

### Tabel parameter

**Dari Tabel 3.7 ([buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52)):**

| Parameter | Nilai buku | Baris kode |
|---|---|---|
| Perubahan sudut minimum | 8° | [:26](../../client_pipeline/webapp/backend/landmark_pipeline.py#L26) (`SEG_HYSTERESIS_DEG`), dipakai di [:71](../../client_pipeline/webapp/backend/landmark_pipeline.py#L71) dan [:85](../../client_pipeline/webapp/backend/landmark_pipeline.py#L85) |
| Jarak minimum perubahan arah | 0,5 detik | [:27](../../client_pipeline/webapp/backend/landmark_pipeline.py#L27) (`SEG_MIN_SEC`), dipakai di [:73-74](../../client_pipeline/webapp/backend/landmark_pipeline.py#L73-L74) dan [:87-88](../../client_pipeline/webapp/backend/landmark_pipeline.py#L87-L88) |
| Minimum window | 3 | [:29](../../client_pipeline/webapp/backend/landmark_pipeline.py#L29) (`MIN_SEG_WINDOWS`), dipakai di [:44](../../client_pipeline/webapp/backend/landmark_pipeline.py#L44) dan [:54](../../client_pipeline/webapp/backend/landmark_pipeline.py#L54) |
| Rentang sudut minimum squat / bench press / deadlift | 12° / 12° / 14° | `rep_counter.min_prominence_deg` ([:183](../../client_pipeline/webapp/backend/landmark_pipeline.py#L183), nilainya di [rep_counter.py:22-26](../../src/app/rep_counter.py#L22-L26)), dipakai di [:49](../../client_pipeline/webapp/backend/landmark_pipeline.py#L49) |
| Bagian rentang sudut tertinggi dibuang | 30% | [:28](../../client_pipeline/webapp/backend/landmark_pipeline.py#L28) (`PHASE_GATE_TOP_FRAC`), dipakai di [:52](../../client_pipeline/webapp/backend/landmark_pipeline.py#L52) |
| Penentuan kelas | majority vote | [:32-36](../../client_pipeline/webapp/backend/landmark_pipeline.py#L32-L36), [:57](../../client_pipeline/webapp/backend/landmark_pipeline.py#L57) |

**Yang tidak ada di Tabel 3.7 (jawab sebagai fakta kode):**
- Rentang minimum **dipinjam** dari prominence repetisi, bukan konstanta sendiri. Buku menulis angka yang sama terpisah.
- Siklus memakai sudut utama **mentah**. Rata-rata bergerak hanya ada di modul repetisi ([buku hlm 41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50)).
- Suara dihitung per **kelas penuh** (postur + fase), dan bila seri menang kelas yang muncul lebih dulu di siklus itu.
- Penutupan yang `too_soon` membiarkan arah tetap naik dan memulai ulang ingatan dari sudut saat itu ([:75-77](../../client_pipeline/webapp/backend/landmark_pipeline.py#L75-L77)).
- Pembalikan turun → naik tidak punya syarat jarak. Waktunya hanya dicatat bila tidak `too_soon`.
- Siklus yang belum ditutup tidak dievaluasi.

### Angka nyata (hitungan tambahan dengan kode resmi, bukan pengujian di buku)

| Angka | Nilai |
|---|---|
| Squat contoh (467 frame) | 6 siklus; 1 kosong; 5 hasil `squat_correct_eccentric`; repetisi penghitung 4 |
| Bench contoh (984 frame) | 13 siklus; 2 kosong; repetisi penghitung 10 (label 7); siklus 13 (di luar set) terbaca `armsspread_eccentric` |
| Deadlift contoh (1.024 frame) | 12 siklus; 5 kosong (siklus 1–3 tanpa window berkelas, siklus 4 rentang 10° < 14°, siklus 12 rentang 8° < 14°); siklus 5 **salah** (`backround_eccentric`, hanya 16 window tersisa: 10 lawan 6); siklus 6–11 `correct_eccentric`; repetisi penghitung 8 (label 6) |
| Pemenang suara per kelas penuh berbeda dari per postur | 0 dari 31 siklus contoh |
| Jeda puncak sampai siklus ditutup (squat contoh) | 0,23; 0,27; 0,34; 0,37; 0,61 detik |
| Siklus lawan repetisi pada 81 video (seluruh video dari detik 0, tanpa Random Forest) | squat 186 lawan 130 (1,43×); bench 292 lawan 174 (1,68×); deadlift 265 lawan 162 (1,64×). Bila sudut dihaluskan 5 frame: 1,33×; 1,40×; 1,33×. Siklus > repetisi di 27 dari 27 video tiap latihan |
| Resmi, Tabel 4.10 ([buku hlm 59](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=68)) | siklus tanpa kelas (X) 19 (16,7%) pada v1 dan 14 (12,3%) pada v2; salah kelas 24 (21,1%) dan 25 (21,9%); tepat 71 dan 75 dari 114 (X dihitung tidak tepat) |

Video contoh berasal dari peserta data pelatihan, jadi ini contoh mekanisme dan bukan ukuran akurasi.

### Jejak "bahasa kode" (fungsi asli, deret buatan)

**Deret A:** dua squat, langkah 0,5 detik (baris yang berubah saja):

| t | sudut | arah sebelum | ekstrem sebelum | Pengecekan | arah sesudah | ekstrem sesudah | `last_confirm_t` | Tutup? |
|---|---|---|---|---|---|---|---|---|
| 0,0 | 170 | None | - | awal: direction = up | up | 170 | - | - |
| 0,5 | 168 | up | 170 | 170 − 168 = 2 < 8, tunggu | up | 170 | - | - |
| **1,0** | 160 | up | 170 | 170 − 160 = 10 ≥ 8; jarak belum ada → tutup | down | 160 | 1,0 | **siklus 1** |
| 3,5 | 98 | down | 100 | 98 ≤ 100: ekstrem turun | down | 98 | 1,0 | - |
| **4,5** | 112 | down | 98 | 112 − 98 = 14 ≥ 8 → arah naik | up | 112 | 4,5 | - |
| 6,5 | 172 | up | 168 | 172 ≥ 168: ekstrem naik | up | 172 | 4,5 | - |
| **7,5** | 155 | up | 172 | 172 − 155 = 17 ≥ 8; jarak 3,0 ≥ 0,5 → tutup | down | 155 | 7,5 | **siklus 2** |
| 9,0 | 100 | down | 105 | 100 ≤ 105: ekstrem turun | down | 100 | 7,5 | - |
| **10,0** | 118 | down | 100 | 118 − 100 = 18 ≥ 8 → arah naik | up | 118 | 10,0 | - |
| 11,5 | 173 | up | 170 | 173 ≥ 170: ekstrem naik | up | 173 | 10,0 | - |
| **12,5** | 158 | up | 173 | 173 − 158 = 15 ≥ 8; jarak 2,5 ≥ 0,5 → tutup | down | 158 | 12,5 | **siklus 3** |

Deret yang sama memberi **3 siklus** tetapi **2 repetisi** di B3. Siklus pertama (ditutup di 1,0 detik) hanyalah potongan awal.

**Deret C:** gerakan goyang tepat setelah arah berubah (waktu tidak seragam):

| t | sudut | arah sebelum | ekstrem sebelum | Pengecekan | arah sesudah | ekstrem sesudah | `last_confirm_t` | Tutup? |
|---|---|---|---|---|---|---|---|---|
| 1,5 | 110 | down | 100 | 110 − 100 = 10 ≥ 8 → arah naik | up | 110 | 1,5 | - |
| 1,75 | 125 | up | 110 | 125 ≥ 110: ekstrem naik | up | 125 | 1,5 | - |
| 1,9 | 112 | up | 125 | 125 − 112 = 13 ≥ 8, tetapi 1,9 − 1,5 = 0,40 < 0,5 (`too_soon`) | up | 112 | 1,5 | tidak ditutup |
| **3,5** | 158 | up | 170 | 170 − 158 = 12 ≥ 8; jarak 2,0 ≥ 0,5 → tutup | down | 158 | 3,5 | **siklus 2** |

**Pemungutan suara (D):** satu siklus buatan dengan 17 window.

| Langkah | Isi |
|---|---|
| Terkumpul | 17 window; 3 dilewati karena kelas atau sudut kosong → 14 window valid |
| Rentang | lo = 99, hi = 171, selisih 72 ≥ 12 (lolos) |
| Batas buang | `cut` = 99 + 72 × 0,7 = 149,4. Window bersudut di atasnya dibuang: 160, 150, 160, 168, 171 |
| Tersisa | 9 window (≥ 3, lolos) |
| Suara kelas penuh | correct_concentric 4; correct_eccentric 3; kneeinward_eccentric 1; kneeinward_concentric 1 |
| Hasil | `squat_correct_concentric` (per postur: correct 7, kneeinward 2) |

**Empat cara hasil kosong (E):**

| Kasus | Contoh | Hasil |
|---|---|---|
| kurang dari 3 window | 2 window valid | `None` |
| rentang kecil | 9 window, sudut 100 sampai 108 (8° < 12°) | `None` |
| sisa kurang dari 3 setelah buang 30% | 5 window (100, 101, 170, 171, 172), sisa hanya 2 | `None` |
| tanpa kelas | semua window kelasnya `None` | `None` |

**Suara terpecah oleh fase (F):** 3 window `kneeinward_eccentric`, 2 `correct_eccentric`, dan 2 `correct_concentric`. Per kelas penuh yang menang `squat_kneeinward_eccentric` (3 lawan 2 lawan 2), padahal per postur yang benar menang (4 lawan 3). Pada 31 siklus contoh hal ini tidak terjadi, dampak umumnya belum diukur.

### Verifikasi dan jejak "bahasa kode" (25 November)

Pemeriksaan bagian B4 terhadap checklist (parameter, simulasi 12 angka, satu siklus 8 window, lima kasus tepi, tujuh pertanyaan F, dan format jawaban). Semua dihitung dengan fungsi asli dari kode. Tidak ada usulan perubahan kode.

#### Hasil cek

- Semua kalimat [buku hlm 41–43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50), Gambar 3.5, dan Tabel 3.7 sesuai kode. Tidak ada kesalahan fakta.
- Sistem yang dipakai buku adalah [landmark_pipeline.py](../../client_pipeline/webapp/backend/landmark_pipeline.py). Di akar proyek ada juga [app.py](../../app.py), yaitu Streamlit versi pertama yang README tandai "tidak dipakai". Salinan fungsi siklus di sana identik secara struktur kode (AST) dan konstantanya sama.
- Tiga penajaman untuk bagian B4:
  1. Squat contoh menghasilkan 6 siklus lawan 4 repetisi. Dua siklus ekstranya adalah potongan pembuka 0,13 detik dan siklus yang ditutup di puncak pertama (penghitung tidak menghitung puncak sebelum lembah pertama).
  2. Jeda 0,23–0,61 detik memakai waktu puncak dari penghitung repetisi (sudut dihaluskan), jadi itu perkiraan.
  3. Alasan rancangan angka ada di komentar kode versi pertama ([app.py:223-227](../../app.py#L223-L227), [:243-246](../../app.py#L243-L246), [:324-325](../../app.py#L324-L325)), tidak di buku. Isinya: 8° adalah hysteresis, 0,5 detik adalah debounce, rentang minimum dipinjam agar goyangan kecil seperti berdiri diam tidak jadi siklus, dan minimal 3 window karena "data kurang, tidak menebak". Boleh dipakai sebagai alasan kami asal Anda sebut itu bukan dari buku.

#### Logika berdasarkan buku ([buku hlm 41-43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50))

- Siklus berlangsung dari penutupan siklus sebelumnya sampai penutupan berikutnya. Arah turun berubah menjadi naik bila sudut naik minimal 8° dari nilai terendah. Siklus ditutup bila arah naik lalu sudut turun minimal 8° dari nilai tertinggi dan jarak dari perubahan arah sebelumnya minimal 0,5 detik.
- Setelah ditutup, window yang terkumpul diperiksa. Hanya window yang punya kelas dan sudut yang dipakai. Syaratnya minimal 3 window dan rentang sudut minimal 12° (squat), 12° (bench press), 14° (deadlift). Bila tidak terpenuhi, hasilnya kosong.
- Sistem menandai 30% bagian tertinggi dari rentang sudut pada siklus itu lalu membuang window di sana. Buku menulis angka 30% adalah "parameter desain dan belum dibandingkan dengan nilai lain".
- Sisa window diperiksa lagi (minimal 3), lalu kelas ditentukan dengan majority vote.
- Buku tidak menjelaskan alasan angka 8°, 0,5 detik, 3, dan 12/12/14°. Buku juga tidak menulis rumus rinci "nilai tertinggi" atau "30%".

#### Logika yang terbukti dari kode, termasuk jawaban F1 sampai F7

| # | Pertanyaan | Jawaban (terverifikasi) |
|---|---|---|
| F1 | Siklus mencakup fase turun dan naik? | **Ya.** Siklus berjalan dari satu penutupan (sudut sudah turun 8° dari puncak) sampai penutupan berikutnya. Isinya turunan, dasar, dan naikan. Siklus pertama hanya potongan pembuka. |
| F2 | Ditutup saat turun ≥ 8° dari titik tertinggi setelah arah naik? | **Ya**, dengan `>=` (tepat 8° juga lolos) dan hanya di cabang arah naik. Yang dibandingkan adalah **nilai ekstrem yang terus diperbarui**, bukan angka sebelumnya. |
| F3 | 0,5 detik dihitung sejak perubahan arah sebelumnya? | **Ya.** `last_confirm_t` mencatat waktu perubahan arah yang terakhir tercatat, baik penutupan (naik→turun) maupun pembalikan turun→naik. Syarat 0,5 detik hanya dipakai untuk **menutup**. Pembalikan turun→naik yang terlalu dekat tetap terjadi, tetapi waktunya tidak dicatat. |
| F4 | 3 window berurutan? | **Tidak harus.** Cukup 3 window valid (punya kelas dan sudut) dalam satu siklus. Diuji dengan window valid yang diselingi window kosong: tetap lolos. |
| F5 | 30% dari apa? | **Rentang relatif:** `cut = terendah + (tertinggi − terendah) × 0,7` dari sudut window valid siklus itu. Window bersudut di atas `cut` dibuang. Bukan 30% jumlah window dan bukan sudut absolut (lihat uji di bawah). |
| F6 | Squat setengah masih lolos? | **Ya.** Contoh sudut hanya 150–170°: rentang 20° ≥ 12°, tersisa 7 window, kelas tetap ditentukan. |
| F7 | Sistem memverifikasi kedalaman squat? | **Tidak.** Ia hanya memeriksa rentang sudut ≥ 12/14° dan jumlah window. Tabel 3.1 juga tidak punya kelas kedalaman. |

#### Simulasi angka

**B. Deret Anda** `170, 140, 110, 90, 94, 98, 120, 150, 175, 180, 177, 172`, diasumsikan tiap angka 0,2 detik:

| No | t | Sudut | Arah sebelum | Ekstrem sebelum | Selisih dari ekstrem | ≥ 8°? | Jarak dari perubahan arah sebelumnya | Hasil |
|---|---|---|---|---|---|---|---|---|
| 1 | 0,0 | 170 | - | - | - | - | - | arah awal naik; ekstrem 170 |
| 2 | 0,2 | 140 | naik | 170 | turun 30 | ya | belum ada, jadi lolos | **siklus 1 ditutup**; arah turun; ekstrem 140; waktu 0,2 dicatat |
| 3 | 0,4 | 110 | turun | 140 | lebih rendah | - | - | ekstrem jadi 110 |
| 4 | 0,6 | 90 | turun | 110 | lebih rendah | - | - | ekstrem jadi 90 (terendah yang dipantau) |
| 5 | 0,8 | 94 | turun | 90 | naik 4 | tidak (4 < 8) | - | tunggu |
| 6 | 1,0 | 98 | turun | 90 | naik 8 | ya (8 ≥ 8) | 0,8 detik (hanya menentukan waktu dicatat) | **arah turun → naik terdeteksi**; ekstrem 98; waktu 1,0 dicatat |
| 7 | 1,2 | 120 | naik | 98 | lebih tinggi | - | - | ekstrem jadi 120 |
| 8 | 1,4 | 150 | naik | 120 | lebih tinggi | - | - | ekstrem jadi 150 |
| 9 | 1,6 | 175 | naik | 150 | lebih tinggi | - | - | ekstrem jadi 175 |
| 10 | 1,8 | 180 | naik | 175 | lebih tinggi | - | - | ekstrem jadi 180 (tertinggi yang dipantau) |
| 11 | 2,0 | 177 | naik | 180 | turun 3 | tidak | - | tunggu |
| 12 | 2,2 | 172 | naik | 180 | turun 8 | ya (8 ≥ 8) | 2,2 − 1,0 = 1,2 detik (≥ 0,5) | **siklus 2 ditutup**; arah turun; ekstrem 172 |

Di angka 11 dan 12, 8° dihitung dari **180** (ekstrem), bukan dari angka sebelumnya. Siklus 1 adalah potongan pembuka. Siklus 2 adalah gerakan penuh (turun 170→90, naik 90→180) dan ditutup tepat di batas 8° karena memakai `>=`.

**Pengaruh jarak waktu antar angka:**
- Dengan 0,1 detik atau 0,5 detik per angka, hasilnya sama.
- Dengan 1/30 detik per angka (30 pesan per detik), siklus 2 **tidak** ditutup. Pembalikan di angka ke-6 terjadi hanya 0,13 detik setelah waktu yang tercatat, jadi waktunya tidak dicatat, dan angka ke-12 hanya 0,33 detik dari catatan 0,033. Dengan 30 pesan per detik, deret 12 angka itu hanya berlangsung 0,37 detik.
- Bila dosen memberi deret tanpa waktu, sebut asumsi Anda (misalnya tiap angka 0,2–0,5 detik).

**D. Kasus uji** (tiap angka 0,2 detik):

| Kasus | Deret | Yang terjadi | Siklus ditutup? |
|---|---|---|---|
| 1 Berdiri diam | 170, 169, 171, 170, 169, 170 | selisih terbesar dari ekstrem 2° (< 8°); ekstrem hanya naik ke 171 | **tidak ada** |
| 2 Turun sedikit lalu naik | 170, 160, 150, 160, 170 | angka ke-2 turun 10° ≥ 8°: siklus pembuka ditutup; angka ke-4 naik 10° ≥ 8°: arah naik; angka ke-5: ekstrem 170 | hanya siklus **pembuka**; squat kecil itu baru ditutup bila nanti sudut turun ≥ 8° dari 170 (rentangnya 20° lolos syarat 12°) |
| 3 Turun lalu berhenti di bawah | 170, 140, 110, 90, 90, 90 | siklus pembuka ditutup di angka ke-2; sesudahnya arah turun dan tidak ada kenaikan 8° | hanya **pembuka**; siklus squat belum ditutup |
| 4 Turun, naik, berhenti di atas | 170, 140, 100, 108, 140, 170, 170 | pembuka ditutup di angka ke-2; arah naik di angka ke-4 (108 − 100 = 8); ekstrem naik ke 170 | **tidak ditutup di 170°**; sistem menunggu sudut turun minimal 8° dari 170 |
| 5 Cukup window, sisa < 3 | 5 window valid, sudut 100, 102, 168, 170, 171 | rentang 71° ≥ 12°; `cut` = 100 + 71 × 0,7 = 149,7; hanya 100 dan 102 yang ≤ `cut` | tersisa 2 (< 3) → **hasil kosong (X)** |

**C. Satu siklus 8 window** (kelas Random Forest buatan, squat):

| No | Sudut | Kelas | Status |
|---|---|---|---|
| 1 | 150 | correct_eccentric | **dibuang** (150 > 145,2) |
| 2 | 120 | correct_eccentric | dipertahankan |
| 3 | 95 | kneeinward_eccentric | dipertahankan |
| 4 | 92 | kneeinward_concentric | dipertahankan |
| 5 | 100 | correct_concentric | dipertahankan |
| 6 | 128 | correct_concentric | dipertahankan |
| 7 | 158 | correct_concentric | **dibuang** |
| 8 | 168 | correct_concentric | **dibuang** |

- Sudut terendah 92, tertinggi 168, rentang 76°, jadi ≥ 12° lolos.
- `cut` = 92 + 76 × 0,7 = 145,2. Tiga window dibuang, **5 tersisa** (≥ 3).
- Suara: correct_concentric 2, correct_eccentric 1, kneeinward_eccentric 1, kneeinward_concentric 1. Hasil fungsi asli: **squat_correct_concentric**.
- Suara dihitung per kelas penuh. Bila dihitung per postur, correct 3 dan kneeinward 2.

**Tiga tafsir "30%"**, diuji pada 8 window yang menggerombol di atas (sudut 170, 169, 168, 167, 166, 100, 99, 98):

| Tafsir | Window dibuang | Tersisa |
|---|---|---|
| (1) 30% dari **rentang sudut** (`cut` = 98 + 72 × 0,7 = 148,4) | 170, 169, 168, 167, 166 | 3 |
| (2) 30% dari **jumlah window** (≈ 2 window tertinggi) | 170, 169 | 6 |
| (3) **sudut absolut** tetap (mis. di atas 150°) | 170 sampai 166 | 3 (kebetulan sama di contoh ini) |

Fungsi asli menyisakan 3 window, jadi kode memakai tafsir (1). Tafsir (3) pasti bukan, karena pada squat setengah (sudut 150–170) `cut` kode = 164 dan 7 window tetap diproses, sedangkan batas absolut 150° hanya menyisakan 1 window.

**Squat setengah** (sudut 168, 163, 158, 153, 150, 152, 157, 162, 167, 170): rentang 20° ≥ 12° lolos, tersisa 7 window, suara eksentrik 4 lawan konsentrik 3, hasil `squat_correct_eccentric`.

#### Modul repetisi lawan modul evaluasi siklus

| Aspek | Repetisi (B3) | Siklus (B4) |
|---|---|---|
| Tujuan | menghitung repetisi | menilai postur satu gerakan penuh (kelas dan peringatan) |
| Sudut | sudut utama dihaluskan rata-rata 5 frame | sudut utama **mentah** |
| Titik balik | puncak atau lembah bila jarak dari ekstrem ≥ 12/12/14° | arah berbalik bila ≥ 8° |
| Jarak waktu | 1,6 detik antar titik **sejenis** | 0,5 detik sejak perubahan arah sebelumnya (hanya saat menutup) |
| Gerbang tambahan | cosine ≥ 0,70 | ≥ 3 window, rentang ≥ 12/12/14°, buang 30%, sisa ≥ 3, majority vote |
| Aturan hitung | hanya puncak yang didahului lembah | setiap penutupan di puncak, termasuk potongan pembuka |
| Hasil | `rep_count` | `cycle_result` (kelas atau kosong) |

Jumlahnya bisa berbeda karena ambangnya lebih longgar (8° lawan 12°, 0,5 lawan 1,6 detik), sudutnya mentah sehingga getaran bisa memecah satu gerakan, dan penutupan pertama (pembuka) tidak pernah dihitung sebagai repetisi. Pada 81 video siklus 1,43× (squat), 1,68× (bench), dan 1,64× (deadlift) jumlah repetisi. Pada deret dua squat di B3 hasilnya 3 siklus lawan 2 repetisi.

#### Perbedaan antara buku dan kode

Tidak ada pertentangan. Yang kode lakukan lebih rinci daripada buku:
- Waktu 0,5 detik memakai `last_confirm_t` dari perubahan arah apa pun yang tercatat. Penutupan yang terlalu dekat tidak menutup siklus, dan ekstrem dimulai ulang dari sudut saat itu.
- Rentang minimum 12/12/14° **dipinjam** dari prominence repetisi (buku menulisnya sebagai parameter sendiri dengan nilai yang sama).
- Suara dihitung per kelas penuh (postur + fase). Bila seri, kelas yang muncul lebih dulu di siklus menang.
- Arah awal dianggap naik, sehingga penurunan ≥ 8° pertama menutup siklus pembuka.

#### Hal yang belum dapat dipastikan

- Alasan memilih 8°, 0,5 detik, 3 window, dan 12/12/14°: tidak di buku. Alasan rancangannya hanya ada di komentar kode versi pertama.
- Dampak suara yang terpecah oleh fase, efek 30%, dan efek majority vote secara terpisah belum diukur.
- Jumlah pesan per detik saat live berbeda antar perangkat ([buku hlm 58](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=67): sebagian frame dapat terlewat). Itu menentukan apakah 0,5 detik terpenuhi pada gerakan cepat, dan tidak bisa dipastikan dari kode saja.
- Kelas pada contoh buatan hanya ilustrasi. Bagaimana Random Forest mengklasifikasi squat setengah tidak diuji.

#### Kesimpulan sederhana untuk sidang, dan cara menghitung sendiri

> Modul siklus menyimpan kelas dan sudut utama tiap window. Siklus ditutup saat sudut turun minimal 8 derajat dari nilai tertingginya dan sudah lewat 0,5 detik dari perubahan arah sebelumnya. Lalu sistem memeriksa minimal 3 window dan rentang sudut minimal 12 atau 14 derajat. Window di 30% rentang tertinggi dibuang dan kelas terbanyak dari sisanya menjadi kelas siklus. Kalau syarat tidak terpenuhi hasilnya kosong dan tidak ditebak. Modul ini tidak memeriksa kedalaman squat dan hanya memeriksa rentang sudut minimal dan jumlah window.

**Cara menghitung sendiri bila dosen memberi deret sudut:**
1. Catat arah (awal: naik) dan ekstrem (angka pertama).
2. Tiap angka baru: bila searah ekstrem (naik: ≥ ekstrem, turun: ≤ ekstrem), ekstrem diganti angka itu. Bila berlawanan, hitung selisih dari ekstrem. Selisih < 8 berarti tunggu.
3. Selisih ≥ 8. Arah naik: cek jarak waktu dari perubahan arah sebelumnya ≥ 0,5 detik. Bila ya, tutup siklus (arah turun, ekstrem = angka itu). Bila tidak, ekstrem diganti angka itu dan arah tetap naik. Arah turun: arah jadi naik dan ekstrem = angka itu, tanpa syarat waktu.
4. Setelah tutup: window valid ≥ 3? Rentang = tertinggi − terendah ≥ 12 (atau 14)? `cut` = terendah + 0,7 × rentang. Buang yang di atas `cut`. Sisa ≥ 3? Pilih kelas terbanyak.

### Teori siklus lawan repetisi (diskusi 26 November)

Bagian ini menjawab tiga pertanyaan yang paling mungkin muncul: apakah siklus konsentrik saja atau campur, kenapa jumlahnya berbeda dari repetisi, dan apakah bisa dibuat sama. **Pengujian resmi kesamaan jumlah keduanya tidak ada.** Semua angka di bagian ini adalah **hitungan tambahan** dengan fungsi asli (`OnlineRepCounter` dan `_update_seg_state`) pada deret sudut buatan dan tiga video contoh. Hasilnya ilustrasi cara kerja, bukan hasil uji.

#### 1. Siklus: konsentrik saja atau campur?

**Campur.** [Buku hlm 41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50) menulis siklus "berlangsung dari penutupan siklus sebelumnya sampai penutupan berikutnya". Siklus ditutup saat arah naik lalu sudut turun minimal 8°. Jadi penutupnya selalu di **awal turunan**, dan satu siklus berisi satu turunan (eksentrik) dan satu naikan (konsentrik).

Tiga pengecualian:
- **Siklus pertama** (awal sesi sampai turunan pertama). Kosong bila sesi mulai berdiri di atas, dan potongan naik saja bila sesi mulai dari bawah.
- **Siklus terakhir.** Tidak ditutup bila gerakan berhenti di puncak, karena belum ada turunan sesudahnya.
- **Goyangan 8° atau lebih** di puncak atau saat jeda. Menutup siklus kecil tambahan yang biasanya kosong.

Akhiran fase pada kelas siklus (`_eccentric`) **bukan** fase siklusnya. Pada 13 siklus berkelas dari tiga video contoh, pemenangnya selalu `_eccentric`, padahal tiap siklus memuat naik dan turun. Layar membuang akhiran itu.

#### 2. Tiga angka, bukan dua

| Angka | Milik | Pertanyaan yang dijawab |
|---|---|---|
| 12° (deadlift 14°) | repetisi | Apakah sudut sudah berbalik arah? Kalau ya, titik balik sah. |
| 8° | siklus | Apakah sudut sudah berbalik arah? Kalau ya, **potong** (siklus ditutup). |
| 12° (deadlift 14°) | siklus | Setelah dipotong: apakah isi potongan cukup bergerak untuk dinilai? |

- **Turun 8** mengukur jarak dari titik tertinggi ke sudut sekarang, di tengah gerakan.
- **Rentang 12** mengukur potongan yang sudah jadi: sudut tertinggi dikurangi terendah di dalam potongan itu. Potongan layak bila rentangnya sama dengan atau lebih besar dari batas.
- Repetisi hanya punya pertanyaan pertama. Siklus punya keduanya.
- Rentang 12/12/14 siklus **dipinjam** dari prominence repetisi: kode memanggil `rep_counter.min_prominence_deg` ([landmark_pipeline.py:183](../../client_pipeline/webapp/backend/landmark_pipeline.py#L183), komentar [:40](../../client_pipeline/webapp/backend/landmark_pipeline.py#L40)). Tabel 3.6 dan 3.7 menulis angka yang sama. Peminjaman ini **tidak ada di buku (fakta kode)**. Buku [buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52) hanya menulis "parameter yang sebagian berbeda", jadi sebagian memang sama.

**Kenapa perlu cek rentang?** Karena pemotongnya peka, ada potongan yang hampir tidak bergerak (berdiri atau goyang). Random Forest selalu menjawab dengan satu kelas (buku [buku hlm 39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=48): ambang confidence tidak digunakan). Tanpa cek, potongan tanpa gerakan tetap mendapat penilaian postur.

**Kenapa 8 lebih kecil dari 12 itu penting.** Potongan yang ditutup oleh turunan kecil rentangnya hanya sekitar 8 sampai 10 derajat, jadi gugur di cek rentang dan hasilnya kosong. Pada 11 deret percobaan, potongan pembuka selalu berentang 8 sampai 10, dan goyang 10° berentang 10. Ini efek cara kerjanya. Komentar kode hanya menyebut tujuannya: goyangan kecil bukan siklus ([app.py:223-227](../../app.py#L223-L227)).

**Dipotong dengan peka, dinilai dengan selektif.** Saat memotong siklus memang lebih longgar daripada repetisi (8°, sudut mentah, 0,5 detik, tanpa cosine). Saat menilai siklus punya saringan sendiri: minimal 3 window berkelas, rentang minimal 12/12/14°, 30% teratas dibuang, dan harus tersisa minimal 3 window. Repetisi tidak punya tahap "kosong". Jangan mengucapkan "penyaring siklus lebih sedikit".

#### 3. Kenapa jumlah siklus lebih banyak dari repetisi

Kedua modul memicu di kejadian yang sama, yaitu awal turunan setelah puncak, tetapi aturannya berbeda.

| | Modul siklus | Modul repetisi |
|---|---|---|
| Sudut | mentah | dihaluskan 5 frame |
| Turun minimal | 8° | 12° (squat, bench), 14° (deadlift) |
| Jarak | 0,5 detik dari perubahan arah | 1,6 detik antar titik sejenis |
| Cara menghitung | tiap turunan dari puncak menutup satu siklus | hanya puncak sesudah ada lembah |
| Di awal | siklus pembuka ikut | puncak pertama tidak dihitung |
| Di akhir | butuh turunan sesudah puncak terakhir | sama |

Empat sebab angkanya beda:
1. **Siklus pembuka.** Di awal sesi orang masih berdiri. Begitu ia mulai turun pertama kali, penutup siklus langsung memotong. Potongan itu hanya berisi berdiri, jadi kosong, tetapi tetap terhitung satu siklus. Repetisi tidak punya potongan seperti itu, dan puncak pertama tidak dihitung karena belum ada lembah. Hasilnya siklus lebih banyak satu. Bila sesi mulai dari bawah, potongan pertama berisi naikan saja dan tetap dinilai.
2. **Gerakan terakhir.** Karena menunggu "mulai turun lagi", repetisi terakhir baru tercatat bila orangnya turun lagi sesudahnya. Bila ia berhenti berdiri di atas lalu menekan Stop, repetisi terakhir tidak tercatat dan siklus terakhirnya tidak ditutup. Itulah "kurang satu" ([buku hlm 68](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=77)).
3. **Gerakan kecil.** Turunan 8 sampai 12 derajat (goyang di puncak, membetulkan posisi, jalan antar set) cukup memotong siklus tetapi belum cukup dihitung repetisi. Gerakan 12 derajat atau lebih bahkan bisa ikut mengubah hitungan repetisi.
4. **Tempo terlalu cepat.** Repetisi menolak titik yang jaraknya kurang dari 1,6 detik, sedangkan siklus tetap terpotong tiap turunan.

Alasan utamanya satu: syarat memotong siklus (turun 8) **lebih mudah dipenuhi** daripada syarat titik balik repetisi (turun 12). Kalau sudut sudah turun 12, berarti sudah turun 8. Jadi setiap kali repetisi terpicu, siklus hampir pasti sudah memotong lebih dulu, tetapi sebaliknya tidak berlaku. Jumlah potongan hampir tidak mungkin lebih sedikit dari repetisi. Yang **layak dinilai** bisa lebih sedikit bila sudut tidak terbaca ([buku hlm 66](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=75), Tabel 4.13 butir 4).

**Yang sebanding dengan Repetisi adalah jumlah siklus berkelas**, bukan "Siklus dinilai". Label "Siklus dinilai" di layar menghitung semua siklus yang ditutup, termasuk yang kosong.

#### 4. Contoh yang bisa dihitung tangan (fungsi asli, angka buatan)

Deret sudut lutut squat, dua repetisi, ada goyang di puncak. Penghalusan modul repetisi dimatikan (`smooth_window=1`) supaya cocok dengan hitungan tangan. Di aplikasi sudutnya dihaluskan dan datang 30 kali per detik, tetapi polanya sama. Skripnya ada di [Lampiran](#skrip-contoh-tangan-siklus-lawan-repetisi).

| Detik | Sudut | Modul siklus (8°) | Modul repetisi (12°) |
|---|---|---|---|
| 0,0-0,6 | 170-171 | berdiri | |
| 1,2 | 162 | **potong** (turun 9 dari 171) → klip 1 | belum, 9 < 12 |
| 1,5 | 155 | | puncak sah, tidak dihitung (belum ada lembah) |
| 3,0 | 110 | | lembah sah |
| 4,8 | 163 | **potong** → klip 2 | belum, 9 < 12 |
| 5,1 | 155 | | puncak sah → **REPETISI 1** |
| 7,8 | 163 | **potong** → klip 3 | belum |
| 8,1-8,7 | 168 → 172 | goyang di puncak | |
| 9,0 | 163 | **potong** → klip 4 | belum, 9 < 12 |
| 9,3 | 155 | | puncak sah → **REPETISI 2** |

| Klip | Isi | Rentang | Hasil |
|---|---|---|---|
| 1 | 170, 171, 170, 164, 162 | 171 − 162 = 9 | **kosong** |
| 2 | 155 … 95 … 172 … 163 | 172 − 95 = 77 | layak dinilai |
| 3 | 155 … 92 … 172 … 163 | 172 − 92 = 80 | layak dinilai |
| 4 | 168, 171, 172, 163 | 172 − 163 = 9 | **kosong** |

Hasil: Repetisi **2**, siklus ditutup **4**, layak dinilai **2**. Di layar: "Repetisi 2", "Siklus dinilai 4", dan "2 siklus lain datanya kurang". "Layak dinilai" di sini baru berarti lolos **cek rentang**. Agar benar-benar diberi kelas masih perlu minimal 3 window berkelas dan minimal 3 window tersisa setelah 30% teratas dibuang.

#### 5. Deret buatan dan video contoh

Deret buatan 170° → 90° → 170°, tiap repetisi 3 detik, mulai dan berhenti di puncak (kecuali disebut):

| Skenario | Repetisi | Siklus ditutup |
|---|---|---|
| 5 repetisi, berhenti di puncak | 4 | 5 |
| 6 repetisi, berhenti di puncak | 5 | 6 |
| 5 repetisi, lalu turun lagi 10° | 4 | 6 (menutup siklus, tetapi < 12°) |
| 5 repetisi, lalu turun lagi 30° | 5 | 6 |
| diam 2 detik di puncak dengan goyang 10° | 4 | 6 |
| dua set, jeda 8 detik dengan goyang 10° | 4 | 6 |
| dua set, jeda 8 detik dengan gerak 16° | 5 | 6 (gerak ≥ 12° ikut mengubah repetisi) |
| 1,5 detik per repetisi | **2** | 5 (jarak minimum 1,6 detik membuang separuh) |
| 2,0 detik per repetisi | 4 | 5 |
| 2,5 detik per repetisi | 4 | 5 |

Tiga video contoh data latih (squat p1 left45, tanpa Random Forest):

| Video | Repetisi | Siklus | Sebab |
|---|---|---|---|
| benar | 4 | 6 | mulai dari bawah: siklus 2 hanya potongan naik, puncak pertama tak dihitung, puncak terakhir terkonfirmasi karena video berakhir dengan turunan |
| lutut masuk | 4 | 5 | siklus pembuka kosong, tidak ada turunan terakhir |
| backbend | 4 | 5 | sama |

Pola video "benar" (4 repetisi, 6 siklus, 5 berkelas) sama dengan Gambar 3.7. Pada 81 video data latih siklus mentah lebih banyak daripada repetisi di 27 dari 27 video untuk tiap latihan. Rasionya squat 1,43, bench 1,68, deadlift 1,64. Penyebab selisih bench dan deadlift lebih besar tidak ditelusuri (dugaan: gerakan menyesuaikan, memasang, dan mengembalikan beban).

#### 6. Apakah bisa dibuat sama?

Menyamakan angka saja **tidak cukup**. Percobaan di salinan (kode proyek tidak diubah): angka siklus disamakan dengan repetisi (12°, 1,6 detik), dengan atau tanpa penghalusan 5 frame. "Berkelas" di bawah = jumlah potongan dengan rentang minimal 12° (perkiraan, tanpa Random Forest dan tanpa aturan 3 window). Pada tiga video contoh perkiraan ini sama dengan jumlah siklus berkelas hasil Random Forest sebenarnya (5, 4, 4).

| Deret | Repetisi | Berkelas sekarang | Bila angka disamakan |
|---|---|---|---|
| 5 repetisi, berhenti di puncak | 4 | 4 | 5 |
| 6 repetisi, berhenti di puncak | 5 | 5 | 6 |
| 5 repetisi, lalu turun lagi 10° | 4 | 5 | 5 |
| 5 repetisi, lalu turun lagi 30° | 5 | 5 | 6 |
| diam di puncak, goyang 10° | 4 | 4 | 5 |
| dua set, jeda 8 detik, goyang 10° | 4 | 4 | 5 |
| 1,5 detik per repetisi | 2 | 4 | 4 |
| 2,0 detik per repetisi | 4 | 4 | 5 |
| video squat benar (mulai dari bawah) | 4 | 5 | 6 |
| video squat lutut masuk | 4 | 4 | 5 |
| video squat backbend | 4 | 4 | 5 |

- **Sekarang**, "berkelas" sama dengan repetisi pada 8 dari 11 deret. Tiga yang beda punya sebab jelas: turun kecil di akhir (+1), tempo 1,5 detik, dan video yang mulai dari bawah (+1).
- **Bila angka disamakan**, **tidak ada satu pun dari 11 deret yang jadi sama.** Potongan pembuka kini lolos cek rentang karena rentangnya otomatis minimal sebesar ambang tutup, jadi saringan yang tadi membuangnya hilang. Hasilnya berkelas sama dengan repetisi tambah satu.
- Untuk benar-benar sama perlu **mengubah desain**: satu detektor bersama untuk kedua modul, membuang potongan pembuka, dan menangani "kurang satu". Itu bukan sekadar mengganti angka.
- **Tidak dilakukan.** Tabel 3.7, kode, dan hasil Bab IV sudah selaras. Statusnya "belum kami coba, bisa jadi saran pengembangan" (Saran 3 dan 4 di [buku hlm 69](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=78)).
- Alasan modul dibuat terpisah (dari buku): repetisi sengaja tidak bergantung pada klasifikasi ([buku hlm 39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=48)), sedangkan siklus justru merangkum hasil klasifikasi ([buku hlm 41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50)).

#### 7. Kalimat lisan

**Untuk "siklus itu apa, dan kenapa beda dari repetisi":**

> Satu siklus adalah satu putaran turun dan naik. Ia berlangsung dari penutupan siklus sebelumnya sampai penutupan berikutnya. Penutupan terjadi saat sudut mulai turun dari puncak. Karena itu satu siklus memuat fase eksentrik dan konsentrik sekaligus. Modul repetisi memakai kejadian yang sama tetapi dengan ambang lebih besar dan aturan tambahan. Jumlahnya bisa berbeda karena kedua modul berjalan terpisah. Contohnya siklus pembuka yang kosong dan gerakan kecil yang hanya menambah siklus.

Kalimat tambahan bila ingin jujur soal batasnya: "Kesamaan jumlah keduanya memang tidak diuji secara khusus."

**Untuk "kenapa angka rentang sama dengan repetisi":**

> Angka rentang sudut pada modul siklus memang sama dengan prominence pada modul repetisi. Angka itu sengaja dipinjam sebagai ukuran gerakan yang cukup besar. Pemotongan siklus memakai ambang yang lebih kecil yaitu 8 derajat. Jadi gerakan kecil bisa memotong siklus tetapi gugur di pemeriksaan rentang dan hasilnya kosong. Karena itu yang sebanding dengan repetisi adalah siklus yang berkelas.

**Untuk "kenapa tidak disatukan":**

> Kedua modul sengaja dibuat terpisah. Modul repetisi tidak bergantung pada hasil klasifikasi. Modul siklus merangkum hasil klasifikasi per gerakan. Menyatukan keduanya menjadi satu detektor bisa menjadi saran pengembangan. Hal itu belum kami coba.

**Jangan diucapkan:** "penyaring siklus lebih sedikit", "kami membuatnya supaya sama", "semua parameternya berbeda", dan "terbukti sebanding".

### Tanya-jawab B4

| # Pertanyaan | Jawaban lisan | Bukti kode | Bukti buku |
|---|---|---|---|
| **B4.1** Apa yang dikerjakan modul evaluasi siklus dan bedanya dengan klasifikasi window? | Klasifikasi memberi satu kelas untuk tiap window. Modul siklus menggabungkan banyak window dalam satu siklus gerakan menjadi satu kelas. Hasil siklus itulah yang menjadi dasar peringatan. | [landmark_pipeline.py:177-191](../../client_pipeline/webapp/backend/landmark_pipeline.py#L177-L191) | [buku hlm 41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50); [buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52) |
| **B4.2** Apa itu siklus dan kapan ia ditutup? | Siklus adalah rentang gerak dari satu penutupan sampai penutupan berikutnya. Ia ditutup saat sudut utama turun minimal 8 derajat dari nilai tertingginya dan sudah lewat 0,5 detik dari perubahan arah sebelumnya. | [:66-80](../../client_pipeline/webapp/backend/landmark_pipeline.py#L66-L80) | [buku hlm 41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50); Gambar 3.5 |
| **B4.3** Bagaimana arah ditentukan dan kenapa 8 derajat? | Arah awal dianggap naik. Saat arah naik nilai tertinggi diingat sampai sudut turun 8 derajat. Saat arah turun nilai terendah diingat sampai sudut naik 8 derajat. Alasan memilih 8 derajat tidak tertulis di buku. | [:63-65](../../client_pipeline/webapp/backend/landmark_pipeline.py#L63-L65), [:67-93](../../client_pipeline/webapp/backend/landmark_pipeline.py#L67-L93) | [buku hlm 41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50); Tabel 3.7; alasan angka **tidak ada di buku** |
| **B4.4** Kenapa ada jarak minimum 0,5 detik dan apa efeknya? | Jarak ini mencegah gerakan goyang yang berdekatan menutup siklus lagi. Kalau penurunan 8 derajat terjadi kurang dari 0,5 detik setelah perubahan arah sebelumnya, siklus tidak ditutup. Alasan memilih 0,5 detik tidak tertulis di buku. | [:73-77](../../client_pipeline/webapp/backend/landmark_pipeline.py#L73-L77), [:87-92](../../client_pipeline/webapp/backend/landmark_pipeline.py#L87-L92) | [buku hlm 41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50); Gambar 3.5; alasan angka **tidak ada di buku** |
| **B4.5** Kenapa siklus memakai sudut utama mentah dan bukan yang dihaluskan? | Rata-rata bergerak hanya ada di modul repetisi. Modul siklus menerima sudut utama apa adanya. Akibatnya getaran sudut bisa memecah satu repetisi menjadi lebih dari satu siklus. Pada 81 video jumlah siklus sekitar 1,4 sampai 1,7 kali jumlah repetisi. | [:155-156](../../client_pipeline/webapp/backend/landmark_pipeline.py#L155-L156), [:180](../../client_pipeline/webapp/backend/landmark_pipeline.py#L180) | [buku hlm 41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50) ("smoothing hanya digunakan pada modul perhitungan repetisi"); [buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52); angka 81 video **tidak ada di buku** (hitungan tambahan) |
| **B4.6** Window apa saja yang ikut dinilai dalam satu siklus? | Hanya window yang punya kelas dan sudut utama. Window yang tidak diprediksi atau yang sudutnya kosong dilewati. | [:42](../../client_pipeline/webapp/backend/landmark_pipeline.py#L42) | [buku hlm 42](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=51); Gambar 3.5 (kotak Window valid ≥ 3?) |
| **B4.7** Kenapa minimal 3 window? | Siklus dengan terlalu sedikit window dianggap belum cukup data. Hasilnya dibuat kosong. Alasan memilih angka 3 tidak tertulis di buku. | [:29](../../client_pipeline/webapp/backend/landmark_pipeline.py#L29), [:44-45](../../client_pipeline/webapp/backend/landmark_pipeline.py#L44-L45), [:54-55](../../client_pipeline/webapp/backend/landmark_pipeline.py#L54-L55) | [buku hlm 42–43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=51); Tabel 3.7; alasan angka **tidak ada di buku** |
| **B4.8** Apa itu rentang sudut minimum dan kenapa 12, 12, dan 14 derajat? | Rentang sudut adalah sudut tertinggi dikurangi sudut terendah dalam satu siklus. Kalau rentangnya kurang dari 12 derajat untuk squat dan bench press atau 14 derajat untuk deadlift, gerakannya dianggap terlalu kecil dan hasilnya kosong. Angkanya sama dengan prominence repetisi. | [:46-50](../../client_pipeline/webapp/backend/landmark_pipeline.py#L46-L50), [:183](../../client_pipeline/webapp/backend/landmark_pipeline.py#L183) | [buku hlm 42](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=51); Tabel 3.7; angka sama dengan Tabel 3.6 [buku hlm 41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50); alasan angka **tidak ada di buku** |
| **B4.9** Kenapa window di 30% rentang tertinggi dibuang? | Bagian atas rentang adalah saat badan hampir tegak atau lengan hampir lurus. Di bagian itu perbedaan postur kurang terlihat. Karena itu window di sana tidak ikut suara. Angka 30% adalah parameter desain dan belum dibandingkan dengan nilai lain. | [:51-53](../../client_pipeline/webapp/backend/landmark_pipeline.py#L51-L53) | [buku hlm 42–43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=51) (kalimat hampir persis sama) |
| **B4.10** Bagaimana majority vote bekerja dan bagaimana bila seri? | Majority vote memilih kelas yang paling sering muncul di window yang tersisa. Kalau jumlahnya seri, kelas yang muncul lebih dulu di siklus itu yang menang. Aturan seri ini tidak ditulis di buku. | [:32-36](../../client_pipeline/webapp/backend/landmark_pipeline.py#L32-L36), [:57](../../client_pipeline/webapp/backend/landmark_pipeline.py#L57) | [buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52); aturan seri **tidak ada di buku** (fakta kode) |
| **B4.11** Apakah suara dihitung per postur atau per kelas beserta fase? | Suara dihitung per kelas penuh yaitu postur beserta fase. Jadi suara satu postur bisa terpecah antara konsentrik dan eksentrik. Pada 31 siklus di tiga video contoh hasilnya tidak pernah berbeda dari hitungan per postur. Dampak umumnya belum kami ukur. | [:53-57](../../client_pipeline/webapp/backend/landmark_pipeline.py#L53-L57) (`kept` berisi kelas penuh) | [buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52) ("kelas yang paling sering muncul"); pemecahan oleh fase **tidak ada di buku** |
| **B4.12** Apa yang terjadi bila hasil kosong? | Hasil siklus tetap dikirim dengan kelas kosong dan tanpa peringatan. Siklus seperti itu dicatat sebagai X dan tidak dipaksakan masuk ke kelas lain. | [:183-191](../../client_pipeline/webapp/backend/landmark_pipeline.py#L183-L191); [warnings_content.py:16-31](../../src/app/warnings_content.py#L16-L31) | [buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52); [buku hlm 66](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=75) (Tabel 4.13 butir 4); Tabel 4.10 [buku hlm 59](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=68) |
| **B4.13** Kenapa siklus pertama sering kosong? | Siklus pertama hanya potongan awal gerakan. Biasanya window-nya belum cukup atau rentang sudutnya belum memenuhi syarat. Karena itu hasilnya kosong. Pada squat contoh siklus pertama hanya berisi 5 pesan sehingga belum ada window berkelas. | [:63-65](../../client_pipeline/webapp/backend/landmark_pipeline.py#L63-L65), [:44-50](../../client_pipeline/webapp/backend/landmark_pipeline.py#L44-L50) | [buku hlm 66](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=75) ("siklus pertama hanya berupa potongan awal gerakan") |
| **B4.14** Kenapa banyak siklus kosong pada deadlift atau bench press? | Satu window hanya dipakai kalau seluruh sudutnya terbaca. Kalau titik tubuh kurang terlihat, banyak window gagal dan siklus kekurangan window. Buku mencontohkan deadlift. | [:42](../../client_pipeline/webapp/backend/landmark_pipeline.py#L42); [:218-221](../../client_pipeline/webapp/backend/landmark_pipeline.py#L218-L221) (cek valid, B2) | [buku hlm 66](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=75) (video 11 dan 17 di Tabel 4.9); [buku hlm 58](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=67) (frame terlewat) |
| **B4.15** Kenapa jumlah siklus berbeda dari jumlah repetisi? | Kedua modul berjalan terpisah dan memakai parameter yang sebagian berbeda. Siklus ditutup pada penurunan 8 derajat dari sudut mentah dengan jarak 0,5 detik. Repetisi memakai rata-rata lima frame dengan prominence 12 sampai 14 derajat dan jarak 1,6 detik. Gerakan awal sebelum lembah pertama membentuk siklus tetapi tidak dihitung sebagai repetisi. | [:26-27](../../client_pipeline/webapp/backend/landmark_pipeline.py#L26-L27) lawan [rep_counter.py:22-26](../../src/app/rep_counter.py#L22-L26) | [buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52) ("dapat berbeda dengan jumlah repetisi karena kedua modul berjalan secara terpisah") |
| **B4.16** Apakah evaluasi siklus memakai hasil penghitung repetisi? | Tidak. Modul siklus punya keadaan sendiri dan tidak membaca hitungan repetisi. Satu-satunya yang dipinjam adalah angka prominence 12 sampai 14 derajat sebagai batas rentang. | [:121](../../client_pipeline/webapp/backend/landmark_pipeline.py#L121), [:183](../../client_pipeline/webapp/backend/landmark_pipeline.py#L183) | [buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52) (terpisah); peminjaman angka **tidak ditulis di buku** (Tabel 3.7 memuat angka yang sama) |
| **B4.17** Kapan hasil siklus muncul dibanding gerakan? | Hasil muncul saat siklus ditutup yaitu ketika sudut sudah turun 8 derajat dari puncak. Pada squat contoh jedanya 0,23 sampai 0,61 detik setelah puncak. | [:78-80](../../client_pipeline/webapp/backend/landmark_pipeline.py#L78-L80), [:181](../../client_pipeline/webapp/backend/landmark_pipeline.py#L181) | [buku hlm 41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50); angka jeda **tidak ada di buku** (hitungan tambahan) |
| **B4.18** Bagaimana dengan siklus terakhir yang belum ditutup? | Siklus yang belum ditutup tidak dievaluasi. Hasilnya baru ada saat sudut turun lagi dari puncak. Karena itu set yang berhenti di atas tidak menghasilkan hasil untuk siklus terakhirnya. | [:181](../../client_pipeline/webapp/backend/landmark_pipeline.py#L181) | [buku hlm 41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50) (aturan penutupan); akibat pada siklus terakhir **tidak ditulis di buku** (fakta kode) |
| **B4.19** Apakah hasil siklus memperbaiki kesalahan klasifikasi window? | Majority vote meredam window yang salah sesekali karena hanya kelas terbanyak yang menang. Contohnya siklus 11 pada deadlift contoh berisi 47 window benar dan 1 window salah dan hasilnya benar. Efeknya belum kami ukur terpisah. | [:56-57](../../client_pipeline/webapp/backend/landmark_pipeline.py#L56-L57) | Tabel 3.7 (majority vote); efek **tidak ada di buku** |
| **B4.20** Apakah evaluasi siklus ada juga saat pelatihan? | Tidak. Modul ini hanya ada di aplikasi. Penilaiannya lewat pengujian orang baru. | [landmark_pipeline.py](../../client_pipeline/webapp/backend/landmark_pipeline.py) (server saja) | [buku hlm 41–43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50); Tabel 4.9–4.10 [buku hlm 58–59](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=67) |
| **B4.21** Dari mana teks peringatan berasal? | Dari kelas siklus. Fungsi get_warning membuang akhiran fase lalu mencari teks peringatannya. Kelas postur benar dan hasil kosong tidak punya peringatan. | [:185](../../client_pipeline/webapp/backend/landmark_pipeline.py#L185); [warnings_content.py:16-31](../../src/app/warnings_content.py#L16-L31) | [buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52) ("teks peringatan apabila diperlukan"); isi teks dibahas di B5 |
| **B4.22** Seberapa baik hasil siklus pada pengujian? | Pengujian orang baru menilai kelas tiap siklus. Hasilnya tepat 62,3% pada v1 dan 65,8% pada v2. Siklus tanpa kelas (X) dihitung tidak tepat dan jumlahnya 16,7% pada v1 dan 12,3% pada v2. | pengujian lewat aplikasi (E2) | Tabel 4.10 [buku hlm 59](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=68); definisi tepat dan X [buku hlm 58](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=67); penyebab [buku hlm 65–66](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=74) |
| **B4.23** Apa itu cek rentang 12 derajat, dan apa bedanya dengan turun 8 derajat? | Turun 8 derajat dipakai untuk memotong siklus dan diukur dari titik tertinggi ke sudut sekarang. Rentang 12 derajat dipakai setelah siklus dipotong dan diukur dari sudut tertinggi sampai terendah di dalam potongan. Rentang menentukan apakah potongan itu cukup bergerak untuk dinilai. | [landmark_pipeline.py:46-50](../../client_pipeline/webapp/backend/landmark_pipeline.py#L46-L50), [:71-72](../../client_pipeline/webapp/backend/landmark_pipeline.py#L71-L72) | [buku hlm 42](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=51) (rentang sudut minimal, kosong bila tidak terpenuhi); alasan memilih angkanya **tidak ada di buku** |
| **B4.24** Siklus itu hanya konsentrik atau campur? | Campur. Satu siklus adalah satu putaran turun dan naik. Ia berlangsung dari penutupan siklus sebelumnya sampai penutupan berikutnya. Pengecualiannya siklus pertama dan siklus yang belum ditutup. | [landmark_pipeline.py:60-93](../../client_pipeline/webapp/backend/landmark_pipeline.py#L60-L93) | [buku hlm 41](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50) ("dari penutupan siklus sebelumnya sampai penutupan berikutnya") |
| **B4.25** Kenapa jumlah siklus lebih banyak dari jumlah repetisi? | Syarat memotong siklus lebih mudah dipenuhi daripada syarat titik balik repetisi. Kalau sudut sudah turun 12 derajat berarti sudah turun 8 derajat. Selain itu siklus pembuka ikut terhitung dan layar menghitung semua siklus termasuk yang kosong. | [landmark_pipeline.py:60-93](../../client_pipeline/webapp/backend/landmark_pipeline.py#L60-L93); [rep_counter.py:93](../../src/app/rep_counter.py#L93) | [buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52) ("dapat berbeda ... parameter yang sebagian berbeda"); penjelasan rinci **tidak ada di buku** (hitungan tambahan) |
| **B4.26** Dosen melihat rentang sudut siklus sama dengan prominence repetisi. Kenapa jumlahnya masih beda? | Angka rentang memang dipinjam dari prominence sebagai ukuran gerakan yang cukup besar. Pemotongan siklus memakai ambang lebih kecil yaitu 8 derajat. Gerakan kecil bisa memotong siklus tetapi gugur di pemeriksaan rentang dan hasilnya kosong. Karena itu yang sebanding dengan repetisi adalah siklus berkelas. | [landmark_pipeline.py:183](../../client_pipeline/webapp/backend/landmark_pipeline.py#L183), komentar [:40](../../client_pipeline/webapp/backend/landmark_pipeline.py#L40) | Tabel 3.6 dan 3.7 (angka sama); [buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52); peminjaman **tidak ada di buku** (fakta kode) |
| **B4.27** Apakah penyaring siklus lebih sedikit daripada repetisi? | Tidak persis. Saat memotong siklus memang lebih longgar. Saat menilai siklus punya empat pemeriksaan sendiri. Jadi dipotong dengan peka dan dinilai dengan selektif. | [landmark_pipeline.py:39-57](../../client_pipeline/webapp/backend/landmark_pipeline.py#L39-L57) | [buku hlm 42-43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=51) |
| **B4.28** Bisakah jumlah siklus dan repetisi dibuat sama? | Menyamakan angka saja tidak cukup. Pada percobaan tambahan potongan pembuka malah ikut lolos pemeriksaan rentang. Untuk benar-benar sama perlu mengubah desain menjadi satu detektor bersama. Itu belum kami coba dan bisa menjadi saran pengembangan. | - | Saran 3 dan 4 [buku hlm 69](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=78); percobaan **tidak ada di buku** (hitungan tambahan) |
| **B4.29** Kenapa angkanya 8 derajat dan bukan 12? | Alasannya tidak ada di buku. Komentar kode versi pertama menyebut 8 derajat sebagai batas agar getaran kecil tidak langsung memotong. Buku tidak membandingkannya dengan nilai lain. | [landmark_pipeline.py:26](../../client_pipeline/webapp/backend/landmark_pipeline.py#L26); [app.py:243-246](../../app.py#L243-L246) | **tidak ada di buku** (alasan dari komentar kode versi pertama) |

### Peta cakupan B4

| Elemen | Pertanyaan |
|---|---|
| Tujuan modul, beda dengan klasifikasi dan repetisi | B4.1, B4.15, B4.16, B4.20 |
| Penutupan siklus (arah, 8°, 0,5 detik, sudut mentah, waktu muncul, siklus terakhir) | B4.2, B4.3, B4.4, B4.5, B4.17, B4.18 |
| Pemeriksaan data (window valid, minimal 3, rentang) | B4.6, B4.7, B4.8 |
| Buang 30% dan majority vote | B4.9, B4.10, B4.11, B4.19 |
| Hasil kosong (X) | B4.12, B4.13, B4.14 |
| Peringatan dan hasil pengujian | B4.21, B4.22 |
| Cek rentang 12 derajat, campur atau konsentrik, siklus lawan repetisi, bisa dibuat sama | B4.23, B4.24, B4.25, B4.26, B4.27, B4.28, B4.29; bagian Teori |

### Catatan istilah

| Istilah | Arti |
|---|---|
| Siklus | Satu rentang gerak dari satu penutupan sampai penutupan berikutnya. |
| Arah naik atau turun | Keadaan `direction` yang menunjukkan sudut utama sedang naik atau turun. |
| Nilai ekstrem (`extreme_val`) | Nilai tertinggi (arah naik) atau terendah (arah turun) sejauh ini. |
| Histeresis (`SEG_HYSTERESIS_DEG`) | Perubahan sudut minimum (8°) sebelum arah dianggap berbalik. |
| Window valid | Window yang punya kelas dan sudut utama. |
| Rentang sudut | Sudut tertinggi dikurangi sudut terendah dalam satu siklus. |
| `cut` | Batas 70% dari rentang. Window di atasnya dibuang. |
| Majority vote | Memilih kelas yang paling sering muncul. |
| Kelas kosong (X) | Siklus yang tidak memenuhi syarat sehingga tanpa kelas. |
| `seg_windows` dan `seg_state` | Daftar window dan keadaan arah milik modul siklus. |
| `get_warning` | Fungsi yang mengubah kelas siklus menjadi teks peringatan (atau tidak ada). |

**Beda live lawan offline** (jawab jujur bila ditanya):
- Modul siklus hanya ada di aplikasi. Tidak ada padanannya di tahap offline atau uji B1, dan hasil resminya ada di E2.
- Jumlah window per siklus bergantung pada jumlah pesan per detik ([buku hlm 58](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=67): sebagian frame dapat terlewat) dan pada hitung mundur. Siklus pertama dimulai sesudah hitung mundur.
- Hitungan tambahan memakai seluruh video dari detik nol, jadi gerakan persiapan dan sesudah set ikut membentuk siklus (misalnya siklus 13 pada bench contoh).

**Verifikasi kode = buku:** Lampiran 2 tidak memuat kode siklus, jadi dicocokkan per kalimat (tabel di awal). Semua kalimat [buku hlm 41–43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=50), Gambar 3.5, dan Tabel 3.7 sesuai kode. Logika kode tidak berubah sejak commit 19 Okt (struktur kode tanpa komentar sama), sebelum buku final 13 Nov.

## B5 Antarmuka dan hasil ke layar

| | |
|---|---|
| **Posisi** | Kotak terakhir sistem langsung. B1–B4 sudah menghasilkan jumlah repetisi dan kelas tiap siklus. B5 hanya menampilkan dan merangkumnya. |
| **Buku** | [buku hlm 43–46](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52) (Gambar 3.6–3.8). Uji: Tabel 4.11 (D1) [buku hlm 60–63](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=69), Tabel 4.12 (E1) [buku hlm 64](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=73), Lampiran 4 [buku hlm 77–78](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=86). |
| **Kode** | [warnings_content.py](../../src/app/warnings_content.py) (inti), [landmark_pipeline.py:177-200](../../client_pipeline/webapp/backend/landmark_pipeline.py#L177-L200), dan bagian tampilan hasil di [index.html](../../client_pipeline/webapp/frontend/index.html). Dari index.html hanya ARTI keluarannya yang dijelaskan, bukan JS-nya. |
| **Tujuan untuk proyek ini** | Mengubah nama kelas teknis seperti `squat_kneeinward_eccentric` menjadi umpan balik yang dimengerti orang di gym: teks, suara, ringkasan. Prinsip dosen "label mengena ke bagian tubuh yang salah dan diberi peringatan" dipenuhi di sini: tiap kelas salah punya pesannya sendiri. |

### Peta buku → kode (sesuai buku)

| # | Kalimat buku (hlm) | Kode | Cocok? |
|---|---|---|---|
| 1 | "memilih jenis latihan yaitu bench press, squat, atau deadlift" (43) | [index.html:160-165](../../client_pipeline/webapp/frontend/index.html#L160-L165). Server memuat model latihan itu: [landmark_pipeline.py:104-110](../../client_pipeline/webapp/backend/landmark_pipeline.py#L104-L110) | sama |
| 2 | "sumber video dari kamera maupun video yang diunggah" (43) | [index.html:167-190](../../client_pipeline/webapp/frontend/index.html#L167-L190): dua sumber, tombol Mulai Kamera dan Mulai Analisis | sama |
| 3 | "mengatur hitung mundur sebelum mulai pada menu Pengaturan" (43) | [index.html:191-194](../../client_pipeline/webapp/frontend/index.html#L191-L194): bawaan 5, batas 0–30. Frame dilewati selama hitung mundur: [landmark_pipeline.py:136-137](../../client_pipeline/webapp/backend/landmark_pipeline.py#L136-L137) dan [161](../../client_pipeline/webapp/backend/landmark_pipeline.py#L161). Layar "Bersiap... N detik": [index.html:327-329](../../client_pipeline/webapp/frontend/index.html#L327-L329) | sama. Nilai bawaan 5 dan frame dilewati **tidak ada di buku (fakta kode)** |
| 4 | Gambar 3.6, panduan layar (44) | [index.html:195-202](../../client_pipeline/webapp/frontend/index.html#L195-L202): "Seluruh badan terlihat", "Kamera di sisi diagonal sekitar 45° atau dari depan", "Hanya satu orang di dalam bingkai" | teks panduan hanya terlihat di gambar. Sejalan dengan keterbatasan 1 [buku hlm 68](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=77) (kamera tanpa ukuran baku) |
| 5 | "menampilkan video pengguna yang dilengkapi dengan bounding box dan skeleton pose" (44) | digambar dari keluaran YOLO dan MediaPipe | di luar B5 (lihat B1) |
| 6 | "menampilkan jumlah repetisi" (44) | `rep_count`: [landmark_pipeline.py:197](../../client_pipeline/webapp/backend/landmark_pipeline.py#L197) → [index.html:639-640](../../client_pipeline/webapp/frontend/index.html#L639-L640) | sama |
| 7 | "hasil evaluasi postur selama latihan berlangsung" (44) | `cycle_result`: [landmark_pipeline.py:183-191](../../client_pipeline/webapp/backend/landmark_pipeline.py#L183-L191) → banner [index.html:653-668](../../client_pipeline/webapp/frontend/index.html#L653-L668) | sama. Kata "banner" dan "Belum cukup data" **tidak ada di 3.3.3.5** |
| 8 | "peringatan dalam bentuk teks dan suara" (44) | Teks: [warnings_content.py:6-31](../../src/app/warnings_content.py#L6-L31). Suara: [index.html:588-608](../../client_pipeline/webapp/frontend/index.html#L588-L608) dan 6 berkas `frontend/audio/*.mp3` | sama. Aturan jeda dan tidak mengulang **tidak ada di buku (fakta kode)** |
| 9 | "ringkasan ... jumlah repetisi dan hasil evaluasi kesalahan postur" (45) | [index.html:490-538](../../client_pipeline/webapp/frontend/index.html#L490-L538) | sama |
| 10 | "Gambar ... siklus yang terdeteksi salah juga ditampilkan" (45) | [index.html:454-480](../../client_pipeline/webapp/frontend/index.html#L454-L480) | tidak bertentangan. Kode menampilkan foto di semua kartu, termasuk "Postur benar" (terlihat di Gambar 3.7) |
| 11 | "tidak disimpan ... tidak menggunakan database maupun akun" (45) | `sessionLog` di browser, direset di [index.html:566](../../client_pipeline/webapp/frontend/index.html#L566). `session_log` di server: [landmark_pipeline.py:123](../../client_pipeline/webapp/backend/landmark_pipeline.py#L123) | sama |
| 12 | "Hasil siklus tetap dikirim meskipun kelas ... kosong" (43, akhir 3.3.3.4) | [landmark_pipeline.py:186-191](../../client_pipeline/webapp/backend/landmark_pipeline.py#L186-L191). Layar: [index.html:665-667](../../client_pipeline/webapp/frontend/index.html#L665-L667) dan [531-533](../../client_pipeline/webapp/frontend/index.html#L531-L533) | sama |

---

### Pertanyaan pembuka dan jawaban lisan

**Dosen:** "Bagaimana hasil klasifikasi Anda sampai menjadi umpan balik bagi pengguna?"

> Modul antarmuka tidak mengklasifikasi dan tidak menghitung repetisi. Ia hanya menampilkan hasil dari modul sebelumnya. Dari server datang dua hal. Pertama jumlah repetisi. Kedua hasil tiap siklus berupa kelas dan teks peringatan. Teks peringatan dicari dari tabel enam pesan berdasarkan kelas siklus. Kelas benar tidak punya pesan sehingga bannernya hijau. Kelas salah punya pesan sehingga bannernya merah dan suara berbunyi. Setelah sesi selesai, semua siklus dirangkum per jenis kesalahan lengkap dengan foto.

---

### Alur (hasil AI → layar)

1. Pengguna memilih latihan dan sumber. Server memuat `{latihan}_rf.pkl` dan konfigurasinya.
2. **Hitung mundur.** Selama `elapsed < countdown_sec` server hanya membalas `countdown_remaining`. Tidak ada repetisi, window, atau siklus. Sampai balasan server pertama tiba, layar menghitung sendiri ([index.html:610-638](../../client_pipeline/webapp/frontend/index.html#L610-L638)).
3. **Tiap pesan balasan** berisi 6 isian: `primary_angle`, `predicted_class`, `confidence`, `rep_count`, `countdown_remaining`, `cycle_result` ([landmark_pipeline.py:193-200](../../client_pipeline/webapp/backend/landmark_pipeline.py#L193-L200)). Angka Repetisi langsung diambil dari `rep_count`.
4. **Selama siklus berjalan**, `cycle_result` masih kosong. Layar menyimpan foto kandidat tiap ≥ 250 ms bersama kelas, keyakinan, dan sudutnya ([index.html:454-468](../../client_pipeline/webapp/frontend/index.html#L454-L468)).
5. **Siklus ditutup** (B4). Server mengisi `cycle_result = {rep_no, class, warning}`, dengan `warning = get_warning(class)`. Layar lalu memilih foto bukti, menyimpan ke `sessionLog`, memutar suara bila lolos aturan, dan mengosongkan kandidat foto ([index.html:644-651](../../client_pipeline/webapp/frontend/index.html#L644-L651)).
6. **Banner** mengikuti siklus terakhir: merah, hijau, atau netral (lihat Tiga aturan layar).
7. **Sesi selesai.** Pada kamera, tombol Stop langsung membuat ringkasan ([index.html:816-834](../../client_pipeline/webapp/frontend/index.html#L816-L834)). Pada unggah video, layar menunggu balasan terakhir lebih dulu supaya siklus terakhir tidak terpotong ([index.html:926-952](../../client_pipeline/webapp/frontend/index.html#L926-L952)). Siklus yang belum ditutup tidak ikut dinilai.

---

### Masuk dan keluar (contoh nyata)

Pipeline server asli, hitung mundur 0, video data latih relawan p1 sudut left45. Ini **contoh jalan, bukan pengujian**. Kolom Suara memakai aturan index.html yang ditiru dalam Python, karena JS berjalan di browser. Waktu video menggantikan jam browser.

Nilai asli yang dikirim server saat siklus 3 video lutut masuk ditutup (detik 6,70):

```python
cycle_result = {"rep_no": 3, "class": "squat_kneeinward_eccentric",
                "warning": "Jaga lutut tetap sejajar ujung kaki, jangan sampai masuk ke dalam"}
```
Layar: banner **merah** "Lutut masuk ke dalam" + teks saran + keterangan "Siklus 3 · squat_kneeinward". Suara tidak berbunyi karena siklus 2 sudah berbunyi dengan kelas yang sama.

**Video squat benar** (467 frame, 15,6 detik)

| Siklus | Detik | `class` dari server | Banner | Suara |
|---|---|---|---|---|
| 1 | 0,13 | None | netral "Belum cukup data" | tidak |
| 2–6 | 2,30 · 5,27 · 8,70 · 11,77 · 15,27 | `squat_correct_eccentric` (semua) | hijau "Postur benar" | tidak |

Ringkasan: Repetisi **4** · Siklus dinilai **6** · "5 dari 5 siklus benar" · "1 siklus lain datanya kurang" · satu kartu "Postur benar · siklus 2, 3, 4, 5, 6". Angka 4 / 6 / 5 dari 5 / 1 kurang sama dengan pola Gambar 3.7 ([buku hlm 45](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=54)). Itu pola yang sama, dan saya tidak menyatakan videonya sama.

**Video squat lutut masuk** (502 frame)

| Siklus | Detik | `class` | Banner | Suara |
|---|---|---|---|---|
| 1 | 0,10 | None | netral | tidak |
| 2 | 3,20 | `squat_kneeinward_eccentric` | MERAH "Lutut masuk ke dalam" | **BUNYI** squat_kneeinward.mp3 |
| 3, 4, 5 | 6,70 · 10,27 · 13,93 | sama | MERAH | tidak (kelas sama, sudah bunyi) |

Ringkasan: Repetisi 4 · Siklus dinilai 5 · "0 dari 4 siklus benar" · "1 siklus lain datanya kurang" · satu kartu "Lutut masuk ke dalam · siklus 2, 3, 4, 5" + saran.

**Video squat punggung membungkuk** (529 frame): polanya sama. Siklus 2–5 `squat_backbend_eccentric`, suara sekali di siklus 2, kartu "Punggung membungkuk · siklus 2, 3, 4, 5". Layar tidak menampilkan fase, tetapi pemenangnya selalu eksentrik. Itu bias model yang sudah dicatat di B4.

---

### Kode inti: get_warning

([warnings_content.py:6-31](../../src/app/warnings_content.py#L6-L31))

```python
WARNING_MESSAGES = {
    "squat_kneeinward": "Jaga lutut tetap sejajar ujung kaki, jangan sampai masuk ke dalam",
    "squat_backbend": "Jaga punggung tetap tegak, jangan membungkuk ke depan",
    "deadlift_backround": "Pertahankan punggung lurus/netral, jangan membulat",
    "deadlift_armsspread": "Posisikan tangan selebar bahu, jangan terlalu lebar",
    "benchpress_headbacklift": "Jaga kepala dan punggung tetap menempel di bench, jangan terangkat",
    "benchpress_armsspread": "Jaga pegangan tangan tidak terlalu lebar",
}

def get_warning_key(predicted_class):
    """Ubah nama kelas (mis. squat_backbend_concentric) jadi kunci pesan (squat_backbend); kelas benar tidak punya pesan."""
    if predicted_class is None:
        return None
    key = predicted_class.rsplit("_", 1)[0]
    if "_correct" in key:
        return None
    return key

def get_warning(predicted_class):
    """Teks peringatan untuk kelas itu, atau None bila tidak perlu."""
    key = get_warning_key(predicted_class)
    if key is None:
        return None
    return WARNING_MESSAGES.get(key)
```

**Tujuan (proyek ini):** mengubah satu dari 18 nama kelas menjadi satu dari enam pesan, atau tanpa pesan. Tanpa ini layar hanya punya nama teknis yang tidak dimengerti orang di gym.

**Urutan baca:** (1) `get_warning` memanggil `get_warning_key`. (2) `rsplit("_", 1)[0]` memotong kata terakhir, yaitu fase. (3) Kunci yang mengandung `_correct` menjadi None, selain itu dicari di `WARNING_MESSAGES`.

| `predicted_class` | setelah `rsplit` | ada `_correct`? | hasil `get_warning` |
|---|---|---|---|
| None | (berhenti di baris 18) | – | None |
| squat_correct_eccentric | squat_correct | ya | None |
| squat_kneeinward_eccentric | squat_kneeinward | tidak | "Jaga lutut tetap sejajar ujung kaki, jangan sampai masuk ke dalam" |
| deadlift_armsspread_concentric | deadlift_armsspread | tidak | "Posisikan tangan selebar bahu, jangan terlalu lebar" |
| benchpress_headbacklift_eccentric | benchpress_headbacklift | tidak | "Jaga kepala dan punggung tetap menempel di bench, jangan terangkat" |

Fase dibuang karena pengguna perlu tahu kesalahan posturnya. Pesan untuk kedua fase memang sama. Alasan ini dari komentar kode versi pertama ([app.py:198-201](../../app.py#L198-L201)), **tidak ada di buku (fakta kode)**.

Fungsi ketiga di berkas ini, `get_warning_audio_path` (baris 34–40), tidak dipakai aplikasi web. Docstring-nya sendiri menyebut itu. Jangan dijelaskan sebagai bagian alur.

---

### Tiga aturan layar (tabel, bukan kode JS)

**Aturan 1. Banner** ([index.html:653-668](../../client_pipeline/webapp/frontend/index.html#L653-L668)), diperiksa berurutan:

| Kondisi | Banner |
|---|---|
| `countdown_remaining` ada | "Bersiap... N detik" |
| belum ada siklus yang ditutup | "Menganalisis siklus gerakan pertama..." |
| siklus terakhir punya `warning` | **merah**: nama kesalahan + teks peringatan + "Siklus n · kunci" |
| siklus terakhir punya kelas, tanpa `warning` | **hijau**: "Postur benar" |
| kelas siklus terakhir kosong | **netral**: "Belum cukup data. Data siklus ini belum cukup untuk dinilai." |

Nama layar ([index.html:271-286](../../client_pipeline/webapp/frontend/index.html#L271-L286)):

| Kunci | Nama layar |
|---|---|
| squat_backbend | Punggung membungkuk |
| squat_kneeinward | Lutut masuk ke dalam |
| deadlift_backround | Punggung membulat |
| deadlift_armsspread dan benchpress_armsspread | Tangan terlalu lebar |
| benchpress_headbacklift | Kepala dan punggung terangkat |

**Aturan 2. Suara** ([index.html:588-608](../../client_pipeline/webapp/frontend/index.html#L588-L608)), diperiksa berurutan:

| Urutan | Pemeriksaan | Bila ya |
|---|---|---|
| 1 | postur (tanpa fase) sama dengan siklus tepat sebelumnya, dan siklus itu sudah bunyi | tidak bunyi, siklus ini ditandai sudah |
| 2 | kelas kosong atau benar | tidak bunyi |
| 3 | < 3 detik sejak suara terakhir | tidak bunyi (tidak ditandai sudah) |
| 4 | selain itu | hentikan suara lama, putar `audio/{kunci}.mp3`, ditandai sudah bila berhasil |

Jejak contoh buatan untuk menjelaskan aturan, bukan keluaran video:

| Siklus | Kunci | Aturan yang berlaku | Suara |
|---|---|---|---|
| 1 | squat_kneeinward | tidak ada siklus sebelumnya, salah, jeda ≥ 3 s | **BUNYI** |
| 2 | squat_kneeinward | sama dengan siklus 1 yang sudah bunyi (aturan 1) | – |
| 3 | squat_correct | benar (aturan 2) | – |
| 4 | squat_kneeinward | sebelumnya squat_correct (beda), salah, jeda ≥ 3 s | **BUNYI lagi** |
| 5 | squat_backbend, 2 detik sesudah suara siklus 4 | beda dari siklus 4, salah, jeda < 3 s (aturan 3) | – |

**Aturan 3. Ringkasan** ([index.html:490-538](../../client_pipeline/webapp/frontend/index.html#L490-L538)):

1. "Repetisi" = repetisi terakhir dari server. "Siklus dinilai" = **semua** siklus yang ditutup, termasuk yang kosong.
2. Siklus berkelas disebut "confirmed". "X dari Y siklus benar" = yang tanpa `warning` dari yang berkelas.
3. Siklus dikelompokkan per postur (tanpa fase). Kartu kesalahan diurutkan lebih dulu.
4. Tiap kartu berisi foto, judul, kunci + nomor siklus, dan saran. Nomor siklus ditambahkan bila ≥ 1,6 detik dari siklus sekelompok sebelumnya.
5. Siklus kosong dilaporkan sebagai "N siklus lain datanya kurang, tidak ditampilkan".

**Foto bukti** ([index.html:454-480](../../client_pipeline/webapp/frontend/index.html#L454-L480)): pilih kandidat yang postur kelasnya sama dengan hasil siklus dan sudutnya di luar 30% teratas rentang siklus itu, lalu ambil yang keyakinannya tertinggi. Bila tidak ada, ambil sudut terendah. Angka 30% sama dengan penyaringan window di B4. **Cara memilih foto tidak ada di buku (fakta kode).**

---

### Tabel parameter (ada di kode, tidak ada di buku)

| Parameter | Nilai | Kode |
|---|---|---|
| hitung mundur bawaan | 5 detik (0–30). D1 memakai 3 detik ([buku hlm 61](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=70)) | [index.html:193](../../client_pipeline/webapp/frontend/index.html#L193) |
| jeda minimum antar suara | 3 detik | [index.html:598](../../client_pipeline/webapp/frontend/index.html#L598) |
| suara tidak diulang untuk postur sama berturut-turut | – | [index.html:592-595](../../client_pipeline/webapp/frontend/index.html#L592-L595) |
| jarak foto kandidat | 250 ms | [index.html:416](../../client_pipeline/webapp/frontend/index.html#L416) |
| bagian teratas rentang sudut yang dihindari saat memilih foto | 30% (di buku 30% hanya untuk window, [buku hlm 42–43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=51)) | [index.html:418](../../client_pipeline/webapp/frontend/index.html#L418) |
| jarak minimum nomor siklus dalam satu kartu | 1.600 ms | [index.html:417](../../client_pipeline/webapp/frontend/index.html#L417) |
| jumlah pesan dan berkas suara | 6 dan 6 | [warnings_content.py:6-13](../../src/app/warnings_content.py#L6-L13) |

---

### Angka nyata

**Hitungan tambahan (bukan di buku):**
- 18 kelas → 6 tanpa peringatan (semua kelas benar), 12 dengan peringatan, 6 pesan unik.
- Gambar 3.8, dibaca dari gambar: 11 repetisi, 20 siklus. Berkelas 8 (backbend 3 + lutut masuk 4 + benar 1), jadi **12 kosong = 60%**.
- Lampiran 4, dihitung ulang dari Tabel L4.2: P4 (repetisi) tidak positif pada R3, R4, R7, R15 (semua nilai 3). P7 (suara) tidak positif pada R1 (3), R5 (3), R15 (2). Nilai 2 hanya satu di seluruh tabel.

**Resmi, D1** (Tabel 4.11, [buku hlm 60–63](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=69)), satu HP Samsung Galaxy S24 FE lewat Chrome:

| No | Modul | Yang diperiksa | Status |
|---|---|---|---|
| 1 | Antarmuka | halaman awal lengkap | Berhasil |
| 2 | Antarmuka | squat + kamera, hitung mundur 3 detik, kotak, skeleton | Berhasil |
| 3 | Klasifikasi Postur | 5 repetisi benar, banner postur benar + nama kelas | Berhasil |
| 4 | Perhitungan Repetisi | berdiri diam, angka tetap 0 | Berhasil |
| 5 | Evaluasi Siklus | banner hijau tanpa teks dan tanpa suara | Berhasil |
| 6 | Evaluasi Siklus | punggung sengaja membungkuk, banner merah + suara | Berhasil |
| 7 | Antarmuka | unggah bench dan deadlift, ringkasan tampil | Berhasil |

Penilaian D1 berfokus pada kesesuaian tampilan dengan keluaran sistem, bukan ketepatan klasifikasi ([buku hlm 60](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=69)).

**Resmi, E1** (Tabel 4.12, [buku hlm 64](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=73)): 16 responden, 12 pernyataan Likert 1–5, keseluruhan **4,36 dan 89,6%**. Kriteria: rata-rata ≥ 4,0 atau positif ≥ 80%.

| Aspek | Rata-rata / positif |
|---|---|
| 2 kotak dan kerangka | 4,69 / 93,8 (rata-rata tertinggi) |
| 4 keterbacaan repetisi | 4,13 / 75,0 (positif terendah, rata-rata terendah bersama aspek 10) |
| 5 nama kesalahan | 4,25 / 87,5 |
| 6 teks peringatan | 4,63 / 87,5 |
| 7 suara peringatan | 4,25 / 81,3 |
| 8 ringkasan | 4,50 / 93,8 |
| 9 gambar siklus salah | 4,25 / 81,3 |

---

### Tanya-jawab B5

| # | Pertanyaan | Jawaban lisan | Bukti kode | Bukti buku |
|---|---|---|---|---|
| B5.1 | Apakah modul antarmuka melakukan proses AI? | Tidak. Klasifikasi dan hitungan repetisi sudah selesai di server. Antarmuka hanya menampilkan dan merangkum hasilnya. Satu-satunya pemetaan adalah dari kelas ke teks peringatan lewat tabel enam pesan. | [landmark_pipeline.py:185-200](../../client_pipeline/webapp/backend/landmark_pipeline.py#L185-L200), [warnings_content.py:26-31](../../src/app/warnings_content.py#L26-L31) | [buku hlm 43–45](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52) |
| B5.2 | Bagaimana kelas diubah menjadi teks peringatan? | Nama kelas dipotong dari kata fase di belakangnya. Hasilnya dicari di tabel enam pesan. Kelas benar tidak punya pesan. | [warnings_content.py:16-31](../../src/app/warnings_content.py#L16-L31) | [buku hlm 44](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=53) (teks dan suara). Bunyi pesan tidak ada di teks buku, hanya 2 terlihat di Gambar 3.8 |
| B5.3 | Siapa yang menulis teks peringatan, dan apakah sudah divalidasi pelatih? | Jenis kesalahan atau tipe kelas ditentukan dari diskusi dengan personal trainer di Derich Fitness Gym. Kalimat pesan peringatannya kami tulis sendiri berdasarkan nama kesalahan itu. Kalimat pesan itu belum divalidasi oleh pelatih. | [warnings_content.py:6-13](../../src/app/warnings_content.py#L6-L13) | [buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39) (pemilihan kelas disesuaikan lewat diskusi bersama PT); [buku hlm 2](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=11) dan 5 (data dan dataset divalidasi bersama PT); isi kalimat pesan **tidak ada di buku** |
| B5.4 | Kenapa fase konsentrik atau eksentrik tidak ditampilkan? | Pengguna perlu tahu kesalahan posturnya. Fase hanya dipakai di dalam untuk model dan penyaringan. Pesannya memang sama untuk kedua fase. | [warnings_content.py:20](../../src/app/warnings_content.py#L20), [index.html:448-452](../../client_pipeline/webapp/frontend/index.html#L448-L452), [app.py:198-201](../../app.py#L198-L201) | tidak ada di buku (fakta kode) |
| B5.5 | Kenapa suara hanya berbunyi sekali walau kesalahan berulang? | Itu keputusan desain agar suara tidak berulang di tiap siklus. Bannernya tetap merah di tiap siklus. Aturan ini belum diuji terpisah. Satu responden menulis bahwa suara tiba-tiba hilang. Penyebabnya bisa aturan ini atau pemblokiran audio di HP dan belum kami periksa. | [index.html:592-598](../../client_pipeline/webapp/frontend/index.html#L592-L598), [576-583](../../client_pipeline/webapp/frontend/index.html#L576-L583) | aturan tidak di buku. Komentar R15: Lampiran 4 [buku hlm 78](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=87). Saran 8: [buku hlm 69](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=78) |
| B5.6 | Kenapa repetisi 4 tetapi siklus 6 (Gambar 3.7)? | Dua modul berjalan terpisah dengan ambang berbeda. Siklus memakai sudut mentah dan ambang yang lebih kecil. Siklus sering memuat potongan pembuka sebelum repetisi pertama. Layar sendiri menulis catatan bahwa jumlahnya bisa berbeda. | [index.html:495](../../client_pipeline/webapp/frontend/index.html#L495), [landmark_pipeline.py:163](../../client_pipeline/webapp/backend/landmark_pipeline.py#L163) dan [180](../../client_pipeline/webapp/backend/landmark_pipeline.py#L180) | [buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52) ("Jumlah siklus ... dapat berbeda") |
| B5.7 | Kenapa "Siklus dinilai" 20 tetapi "1 dari 8 siklus benar" (Gambar 3.8)? | Angka 20 menghitung semua siklus yang ditutup termasuk yang kosong. Angka 8 hanya siklus yang punya kelas. Selisihnya 12 siklus yang datanya kurang. Kata dinilai di label itu memang longgar. | [index.html:493](../../client_pipeline/webapp/frontend/index.html#L493), [497-500](../../client_pipeline/webapp/frontend/index.html#L497-L500), [531-533](../../client_pipeline/webapp/frontend/index.html#L531-L533) | [buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52) (hasil tetap dikirim walau kosong). Label hanya di Gambar 3.7–3.8 |
| B5.8 | Di Gambar 3.8, 12 dari 20 siklus kosong (60%). Bukankah di Tabel 4.10 hanya 12-17%? | Video Gambar 3.8 adalah video tester 1 yang menggabungkan klip squat backbend dan kneeinward. Itu contoh tampilan dan bukan ukuran kinerja. Ukuran resmi siklus tanpa kelas ada di Tabel 4.10 yaitu 16,7% dan 12,3%. Dugaan kami sambungan klip dan jeda menambah siklus kosong tetapi penyebab pastinya belum kami telusuri. | alasan kosong: [landmark_pipeline.py:39-57](../../client_pipeline/webapp/backend/landmark_pipeline.py#L39-L57) | Tabel 4.10 [buku hlm 59](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=68), Tabel 4.13 butir 4 [buku hlm 66](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=75), Gambar 3.8 [buku hlm 46](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=55) |
| B5.9 | Bagaimana foto di ringkasan dipilih, dan apakah itu bukti? | Layar menyimpan foto kandidat tiap 250 milidetik. Untuk tiap siklus dipilih foto yang kelas posturnya sama dengan hasil siklus. Foto diambil di luar 30% teratas rentang sudut dan dipilih yang keyakinannya tertinggi. Foto hanya pengingat gerakan dan bukan bukti. | [index.html:416-418](../../client_pipeline/webapp/frontend/index.html#L416-L418), [454-480](../../client_pipeline/webapp/frontend/index.html#L454-L480) | [buku hlm 45](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=54) (foto ditampilkan). Cara memilih tidak di buku |
| B5.10 | Apa yang terlihat bila siklus tidak punya kelas? | Bannernya netral dan bertuliskan Belum cukup data. Di ringkasan siklus itu masuk hitungan siklus lain yang datanya kurang. Sistem tidak menebak kelasnya. | [index.html:665-667](../../client_pipeline/webapp/frontend/index.html#L665-L667), [531-533](../../client_pipeline/webapp/frontend/index.html#L531-L533) | [buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52). Teks layar tidak di buku. Sebab: [buku hlm 66](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=75) dan 68 |
| B5.11 | Apa gunanya hitung mundur dan apa yang terjadi pada gerakan selama itu? | Hitung mundur memberi waktu bagi pengguna untuk bersiap. Selama itu server tidak menghitung repetisi dan tidak membentuk window. Gerakan sebelum hitungan habis tidak dinilai. | [landmark_pipeline.py:136-137](../../client_pipeline/webapp/backend/landmark_pipeline.py#L136-L137), [161](../../client_pipeline/webapp/backend/landmark_pipeline.py#L161) | [buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52) (pengaturan), [buku hlm 61](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=70) (3 detik). Frame dilewati tidak di buku |
| B5.12 | Apakah ringkasan atau foto disimpan? | Tidak. Hasil hanya ada di memori sesi. Hasil hilang saat halaman ditutup. Aplikasi tidak memakai database maupun akun. | [index.html:566](../../client_pipeline/webapp/frontend/index.html#L566), [landmark_pipeline.py:123](../../client_pipeline/webapp/backend/landmark_pipeline.py#L123) | [buku hlm 45](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=54), [buku hlm 31](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=40) |
| B5.13 | Apa hasil uji antarmuka (D1)? | Ada tujuh skenario di satu HP Samsung Galaxy S24 FE lewat Chrome. Semuanya berstatus Berhasil. Suara diuji pada skenario 5 dan 6. Penilaiannya soal kesesuaian tampilan dengan keluaran sistem dan bukan ketepatan klasifikasi. | – | Tabel 4.11 [buku hlm 60–63](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=69) |
| B5.14 | Apa hasil kuesioner (E1) dan apa batasnya? | Enam belas responden menilai dua belas pernyataan. Rata-rata keseluruhan 4,36 dan penilaian positif 89,6%. Kriteria rata-rata minimal 4,0 atau positif minimal 80% terpenuhi. Ini menilai penerimaan tampilan dan bukan akurasi klasifikasi. | – | Tabel 4.12 [buku hlm 64](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=73) |
| B5.15 | Aspek mana yang paling rendah? | Keterbacaan hitungan repetisi dengan 4,13 dan 75,0% positif. Itu satu-satunya aspek di bawah 80% positif. Kriteria tetap terpenuhi karena rata-ratanya di atas 4,0. Kuesioner tidak menanyakan sebabnya. Hitungan yang sering kurang satu repetisi adalah dugaan yang masuk akal tetapi belum dibuktikan. | [index.html:491-492](../../client_pipeline/webapp/frontend/index.html#L491-L492) | Tabel 4.12 [buku hlm 64](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=73), Lampiran 4 [buku hlm 77–78](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=86), keterbatasan 4 [buku hlm 68](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=77) |
| B5.16 | Apakah sudah diuji di banyak HP dan browser? | Belum. Uji antarmuka memakai satu HP dan satu browser. Buku sendiri menyebut uji suara di berbagai browser dan perangkat sebagai saran pengembangan. | [index.html:576-583](../../client_pipeline/webapp/frontend/index.html#L576-L583) (HP memblokir audio otomatis) | [buku hlm 60](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=69), saran 8 [buku hlm 69](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=78) |

---

### Peta cakupan B5

| Bagian buku | Di bagian ini |
|---|---|
| [buku hlm 43](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52) pilihan, sumber, Mulai, Pengaturan | Peta buku → kode baris 1-3, B5.11 |
| [buku hlm 44](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=53) Gambar 3.6 | Peta buku → kode baris 4, B5.4 |
| [buku hlm 44](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=53) teks dan suara | Kode inti get_warning, Aturan 1 dan 2, B5.2–B5.5 |
| [buku hlm 45](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=54) Gambar 3.7 | Alur, Masuk dan keluar, B5.6 |
| [buku hlm 45](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=54) ringkasan, foto, tanpa database | Aturan 3 (ringkasan), B5.9, B5.10, B5.12 |
| [buku hlm 46](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=55) Gambar 3.8 | Angka nyata, B5.7, B5.8 |
| [buku hlm 60–64](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=69), 77–78 (D1, E1) | Angka nyata, B5.13–B5.16 |
| **tidak dicakup** | kotak dan skeleton (B1), repetisi (B3), siklus dan kelas (B4) |

### Catatan istilah dan beda live lawan offline

- **Banner:** kotak hasil di bawah video. Istilah ini hanya muncul di Tabel 4.11, bukan di 3.3.3.5.
- **Kelas vs kunci:** kelas = 18 nama (postur + fase). Kunci = nama tanpa fase (3 postur benar + 6 salah).
- **Kartu (kelompok):** satu kartu per kunci postur di ringkasan.
- **"Datanya kurang":** siklus tanpa kelas.
- **"Tangan terlalu lebar"** dipakai untuk dua kunci (deadlift dan bench). Teks sarannya berbeda per latihan.
- **Live lawan offline:** tidak ada padanan di tahap A. Tahap offline tidak punya layar. D1 dan E1 adalah satu-satunya uji untuk bagian ini.

### Kode lawan buku (catatan jujur kecil)

Setiap kalimat [buku hlm 43–45](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=52) punya padanan kode, dan tidak ada janji buku yang tidak ada di kode. Hal kecil yang bisa ditanyakan:

1. **Gambar 3.7** berjudul "Proses Latihan", tetapi gambarnya sudah memuat panel Ringkasan Sesi dan tulisan "Analisis selesai. Lihat ringkasan sesi." Jadi diambil setelah analisis unggah selesai, saat video sudah bisa diputar ulang (0:00/0:18). Cukup dijelaskan lisan.
2. Hlm 45 menyebut foto siklus salah "juga" ditampilkan. Kode menampilkan foto di semua kartu. Tidak bertentangan.
3. Label "Siklus dinilai" menghitung siklus kosong (B5.7).
4. Pesan peringatan, istilah "banner", dan bunyi "Belum cukup data" tidak ada di teks 3.3.3.5.

Buku tidak perlu diubah untuk B5.
5. Video **Gambar 3.8** adalah `squat_mixed-backbend-kneeinward_tester1_InShot...mp4` (data/raw_videos/testing/tester1, video campuran yang diolah dengan InShot). Penyebab 12 dari 20 siklus kosong belum ditelusuri.

### Daftar periksa demo

1. Volume menyala. Tekan tombol Mulai dari halaman itu sendiri, karena klik itu yang membuka kunci audio di HP.
2. Atur hitung mundur (3 detik seperti D1) dan sudah siap di posisi sebelum habis.
3. Urutan: gerakan benar dulu (hijau, tanpa suara), lalu satu kesalahan yang jelas (merah, suara sekali). Jelaskan di depan bahwa suara tidak diulang untuk kelas yang sama.
4. Akhiri dengan Stop atau tunggu "Analisis selesai", lalu tunjukkan ringkasan: kartu, foto, saran.
5. Siapkan jawaban B5.6 dan B5.7, karena Repetisi dan Siklus dinilai pasti berbeda.
6. Jangan memakai deadlift benar oleh orang baru sebagai contoh "benar". Risikonya terbaca "Punggung membulat" (QA 18 Nov). Demo adalah ilustrasi, bukan bukti.

Hasil uji pra-demo 18 November dan catatan rekaman ada di [Lampiran](#uji-pra-demo-18-november).

### Rencana rekaman PT (Senin 30 November, belum pasti)

Demo adalah **ilustrasi, bukan bukti** (bukti ada di Bab IV). Dosen pembimbing menyatakan demo bebas. Rencana:

1. **Satu video per orang**, latihan dan sudut yang sama untuk kedua orang: tester baru (squat dari kiri) dan PT (squat dari kiri 45°). PT kemungkinan salah satu dari dua partisipan PT di data latih ([buku hlm 28](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=37)), jadi masuk kategori "orang dari data latih". Jangan menjanjikan F1 0,92 di demo.
2. **Aturan pilih ditetapkan sebelum merekam**, dan video tidak dipilih ulang karena hasil jelek. Video tidak dipotong sampai membuang kesalahan. Bila dipotong, sebutkan.
3. **Satu set per rekaman.** Jalan atau menyesuaikan di tengah menambah siklus kosong (lihat teori di B4).
4. **Mulai berdiri di atas**, tempo 2,5 sampai 3 detik per repetisi (jangan di bawah 2 detik), hitung mundur 3 sampai 5 detik.
5. **Satu repetisi lebih banyak** dari yang ingin dilaporkan, lalu berhenti di atas tanpa gerak tambahan. Ini menyesuaikan dengan keterbatasan "kurang satu" di buku ([buku hlm 68](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=77)). Bila ditanya, katakan terus terang.
6. **Mode unggah:** isi hitung mundur 0 atau beri jeda berdiri minimal 5 detik di awal video.
7. Suara hanya bunyi sekali untuk postur salah yang sama berturut-turut. Jelaskan di depan supaya tidak dikira rusak.
8. **Cadangan bila PT tidak bisa Senin:** rekam Selasa 1 atau Rabu 2 Desember, atau pakai video PT dari data latih lewat mode unggah dengan keterangan "bagian data latih", atau pakai video tester saja.

## Lampiran

Bagian ini memuat rumus singkat, dua skrip yang bisa dijalankan sendiri, hasil uji pra-demo 18 November, dan daftar skrip pembuat "hitungan tambahan". Rumus lengkap tahap offline ada di Lampiran [BAHAN_SIDANG.md](BAHAN_SIDANG.md).

### Rumus yang dipakai di bagian B

| Rumus | Bentuk | Contoh hitung | Di kode |
|---|---|---|---|
| Persamaan 5, Min-Max (live, per window) | (nilai − min) / (max − min), hanya pada 165 kolom sudut | lutut kiri min 39,22 dan max 180,00: (91,0 − 39,22) / (180,00 − 39,22) = 51,78 / 140,78 = **0,368** | [window_scaler.py:54-66](../../src/features/window_scaler.py#L54-L66) |
| Persamaan 4, cosine similarity | (A · B) / (‖A‖ × ‖B‖) pada vektor 11 sudut | mainan: A = (3, 4), B = (4, 3): hasil kali titik 24, panjang 5 dan 5, jadi 24 / 25 = **0,96** | [rep_counter.py:5-15](../../src/app/rep_counter.py#L5-L15) |
| Persamaan 12, MAE (ternormalisasi) | (1/n) Σ \|sistem − sebenarnya\| / sebenarnya | sebenarnya 5 dan sistem 4: \|4 − 5\| / 5 = **0,2** | [B1_repetisi.py:168-169](../../docs/pengujian/B1_repetisi/B1_repetisi.py#L168-L169) |
| Titik balik repetisi | puncak sah bila ekstrem − sudut ≥ prominence (12, 12, 14) | 172 − 160 = 12 ≥ 12 → sah (tepat 12 juga lolos) | [rep_counter.py:93](../../src/app/rep_counter.py#L93), [:105](../../src/app/rep_counter.py#L105) |
| Penutupan siklus | tutup bila arah naik, ekstrem − sudut ≥ 8, dan jarak ≥ 0,5 detik | 180 − 172 = 8 ≥ 8 → tutup | [landmark_pipeline.py:60-93](../../client_pipeline/webapp/backend/landmark_pipeline.py#L60-L93) |
| Batas 30% | cut = terendah + (tertinggi − terendah) × 0,7; window di atas cut dibuang | 92 + 76 × 0,7 = **145,2** | [landmark_pipeline.py:52-53](../../client_pipeline/webapp/backend/landmark_pipeline.py#L52-L53) |

### Skrip jejak titik balik

Menjalankan kelas asli `OnlineRepCounter` pada deret sudut buatan dengan penghalusan dimatikan. Simpan di mana saja (misalnya Desktop), lalu jalankan dari folder proyek: `venv\Scripts\python C:\Users\totit\Desktop\trace_titik_balik.py`. Skrip hanya membaca kode, tidak mengubah berkas proyek. Hasilnya dipakai di Jejak 3 dan Jejak 6 pada [B3](#jejak-bahasa-kode-dari-diskusi-23-november).

```python
import sys

sys.path.insert(0, ".")  # jalankan dari folder proyek
from src.app.rep_counter import OnlineRepCounter

def jalankan(judul, sudut, jarak_min=1.6, langkah=0.5):
    # smooth_window=1: sudut tidak dihaluskan supaya angkanya mudah dibaca
    c = OnlineRepCounter("squat", min_prominence_deg=12, min_distance_sec=jarak_min, smooth_window=1)
    print("\n" + judul)
    print("%-3s %-5s %-5s %-8s %-8s %-4s  %s" % ("i", "t", "sudut", "arah", "ekstrem", "rep", "kejadian"))
    for i, a in enumerate(sudut):
        t = i * langkah
        arah0, rep0 = c._direction, c.rep_count
        c.update(float(a), t)
        kejadian = ""
        if arah0 is not None and c._direction != arah0:
            if c._direction == "falling":
                if c._last_peak_time != t:
                    kejadian = "kandidat PUNCAK, ditolak jarak"
                elif c.rep_count > rep0:
                    kejadian = "PUNCAK dikonfirmasi -> repetisi +1"
                else:
                    kejadian = "PUNCAK dikonfirmasi, belum dihitung (belum ada lembah)"
            else:
                kejadian = "LEMBAH dikonfirmasi" if c._last_valley_time == t else "kandidat LEMBAH, ditolak jarak"
        print("%-3d %-5.1f %-5d %-8s %-8s %-4d  %s" % (i, t, a, c._direction, "%.0f" % c._extreme_value, c.rep_count, kejadian))

A = [170, 168, 160, 150, 130, 110, 100, 98, 100, 112, 130, 150, 168, 172, 170, 155, 130, 105, 100, 102, 118, 145, 170]
jalankan("A. dua squat, berhenti di atas", A)
jalankan("A2. sama, ditambah 168 dan 150", A + [168, 150])
B = [170, 150, 120, 100, 112, 140, 170, 150, 165, 150]
jalankan("B. gerbang jarak 1,6 detik", B)
jalankan("B2. gerbang jarak dimatikan", B, jarak_min=0.0)
```

### Skrip contoh tangan siklus lawan repetisi

Menjalankan fungsi asli `_update_seg_state` (siklus) dan `OnlineRepCounter` (repetisi, penghalusan dimatikan) pada satu deret sudut buatan. Hasilnya dipakai di bagian Teori pada [B4](#teori-siklus-lawan-repetisi-diskusi-26-november). Jalankan dari folder proyek dengan `venv\Scripts\python.exe`. Skrip hanya membaca kode.

```python
"""Contoh yang bisa dihitung tangan: dua modul asli pada satu deret sudut kecil (penghalusan repetisi dimatikan, smooth_window=1,
supaya angka cocok dengan hitungan tangan). Hanya baca; kode proyek tidak diubah."""
import sys

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = r"C:\Users\totit\Downloads\skripsi-postur-gym"
sys.path.insert(0, ROOT)
sys.path.insert(0, ROOT + r"\client_pipeline\webapp\backend")

import landmark_pipeline as lp
from src.app.rep_counter import OnlineRepCounter

SERI = [
    (0.0, 170), (0.3, 171), (0.6, 170), (0.9, 164), (1.2, 162), (1.5, 155), (1.8, 140), (2.1, 115), (2.4, 95), (2.7, 98),
    (3.0, 110), (3.3, 135), (3.6, 160), (3.9, 172), (4.2, 171), (4.5, 168), (4.8, 163), (5.1, 155), (5.4, 140), (5.7, 112),
    (6.0, 92), (6.3, 100), (6.6, 125), (6.9, 150), (7.2, 170), (7.5, 172), (7.8, 163), (8.1, 168), (8.4, 171), (8.7, 172),
    (9.0, 163), (9.3, 155), (9.6, 140),
]

c = OnlineRepCounter("squat", min_prominence_deg=12.0, min_distance_sec=1.6, smooth_window=1, min_pattern_similarity=None)
st = {"direction": None, "extreme_val": None, "last_confirm_t": None}
klip, n_klip = [], 0
prev_rep, prev_pk, prev_vl = 0, None, None
print("%-5s %-6s | %-34s | %s" % ("detik", "sudut", "MODUL SIKLUS (turun/naik 8 derajat)", "MODUL REPETISI (turun/naik 12 derajat)"))
semua = []
for t, a in SERI:
    c.update(float(a), t)
    klip.append(a)
    tutup = lp._update_seg_state(st, float(a), t)
    siklus_txt, rep_txt = "", ""
    if tutup:
        n_klip += 1
        rentang = max(klip) - min(klip)
        semua.append((n_klip, list(klip), rentang))
        siklus_txt = "POTONG -> klip %d (rentang %d)" % (n_klip, rentang)
        klip = []
    if c._last_peak_time != prev_pk:
        prev_pk = c._last_peak_time
        rep_txt = "puncak sah" + (" -> REPETISI +1 (jadi %d)" % c.rep_count if c.rep_count != prev_rep else " (tidak dihitung: belum ada lembah)")
        prev_rep = c.rep_count
    if c._last_valley_time != prev_vl:
        prev_vl = c._last_valley_time
        rep_txt = "lembah sah"
    print("%-5.1f %-6d | %-34s | %s" % (t, a, siklus_txt, rep_txt))

print("\nIsi tiap klip dan pemeriksaan rentang (tertinggi - terendah, batas 12 derajat):")
for n, isi, r in semua:
    print("  klip %d: %s -> tertinggi %d, terendah %d, rentang %d -> %s" % (n, ", ".join(str(x) for x in isi), max(isi), min(isi), r, "LAYAK DINILAI" if r >= 12 else "KOSONG (hanya goyang/berdiri)"))
print("\nHASIL: repetisi %d | siklus ditutup %d | siklus layak dinilai %d" % (c.rep_count, n_klip, sum(1 for _, _, r in semua if r >= 12)))
```

### Uji pra-demo 18 November

Hasil uji seluruh aplikasi sebelum merekam demo (lewat perintah resmi di port 8600, Chrome asli di laptop peneliti, kamera diganti video uji). Berkas proyek tidak diubah dan server uji dimatikan sesudahnya.

Dijalankan lewat perintah resmi (port 8600) dengan Chrome asli di laptop peneliti. Kamera diganti video uji ("kamera palsu"), jadi webcam asli belum dipakai.

| Yang diuji | Hasil |
|---|---|
| Halaman, model, 6 berkas suara | semua terbuka; alamat terlarang ditolak |
| Koneksi 3 latihan | siap; kiriman "tanpa orang" tetap dibalas |
| Tampilan | default benar (Squat, Kamera, hitung mundur 5 detik); rapi di 1366×768, 1920×1080, dan HP 390 px tanpa geser samping |
| Unggah 6 video | semua selesai: ringkasan, foto, teks peringatan, suara, putar ulang kerangka |
| Kamera, 3 latihan | hitung mundur 5→1, kelas, peringatan, dan suara jalan |
| Sesi 2 menit nonstop | stabil: 36 repetisi, memori ≤93 MB |
| Pindah unggah ↔ kamera | aman; ringkasan lama bersih |
| Izin kamera ditolak | muncul "Terjadi kendala: Permission denied" |
| Kecepatan | deteksi + pose ±11 ms per frame, cukup untuk 30 frame/detik |
| Galat konsol | tidak ada (hanya satu peringatan Chrome soal canvas, tidak berbahaya) |

**Hasil per contoh gerakan (untuk memilih isi rekaman)**
- **Squat benar:** 4 dari 4 siklus benar. Pada 2 menit, 32 dari 36 benar; 4 siklus kena peringatan "Lutut masuk" palsu.
- **Squat lutut masuk:** campuran. Pada tiga uji, 42–80% siklus terbaca lutut masuk, dan hasilnya berbeda tiap ulang.
- **Bench kepala terangkat:** konsisten terbaca kepala terangkat, tapi sekitar 40–55% siklus "Belum cukup data".
- **Deadlift tangan terlalu lebar:** konsisten terbaca benar, tapi sering "Belum cukup data".
- **Deadlift benar (orang baru):** 2 dari 2 kali terbaca "Punggung membulat", jadi salah.
- **Bench benar:** tidak ada di 6 video uji, jadi hasilnya belum terlihat.

**Catatan saat rekaman**
1. Coba 1–2 kali per gerakan dulu, lalu rekam contoh yang terbaca jelas. Di buku (pengujian orang baru), titik lemahnya memang deadlift benar, squat punggung melengkung ke belakang, dan bench benar yang tertukar dengan kepala terangkat. Demo tetap ilustrasi, bukan bukti akurasi.
2. Masukkan seluruh badan sampai kaki ke layar, dengan kamera sekitar 45° dari samping. Kalau tumit kurang terlihat, siklus jadi "Belum cukup data".
3. Suara hanya bunyi untuk postur salah (jeda minimal 3 detik), jadi perlu satu gerakan salah untuk memperlihatkannya. Pemutaran berhasil di uji, tetapi suaranya tidak bisa didengar saat uji. Cek volume laptop dan pastikan perekam layar menangkap suara sistem, bukan hanya mikrofon.
4. Jangan buka panel "Info teknis", karena tulisannya masih "PASTI, bukan dugaan". Berkas proyek tidak diubah. Kalau teksnya mau diganti, minta potongan kode persisnya.
5. Rekam saat online. Halaman memuat pustaka dari internet saat pertama dibuka, dan tanpa internet belum diuji. Buka halaman sekali dulu sebelum mulai.
6. Kamera yang diminta adalah kamera depan (webcam bawaan). Klik Izinkan saat Chrome bertanya. Kalau sempat ditolak, klik ikon kamera di address bar lalu muat ulang.
7. Hal berikut normal: hitung mundur 5 detik di awal, siklus pertama biasanya "Belum cukup data", dan siklus bisa lebih banyak dari repetisi. Untuk mode unggah video, isi hitung mundur 0, kalau tidak, awal video terbuang.

**Belum diuji:**
- webcam asli (tidak diakses demi privasi);
- Cloudflare tunnel atau HP lewat internet, karena membuka akses publik sementara dan perlu izin Anda;
- suara yang benar-benar terdengar;
- jaringan kampus;
- orang yang berbeda dari video uji.

### Daftar hitungan tambahan dan skrip sumbernya

Semua angka berlabel "hitungan tambahan" di berkas ini dibuat oleh skrip baca-saja yang memanggil **kode resmi** (tidak mengubah berkas proyek). Skrip disimpan di luar repositori, di folder `C:\Users\totit\Downloads\skripsi-alat-sidang\` (salinan dari folder sementara sesi). Jalur di dalam beberapa skrip masih menunjuk folder sementara dan perlu disesuaikan bila dijalankan ulang.

| Angka | Bagian | Skrip |
|---|---|---|
| Titik 11 sudut, fitur 363, keyakinan 0,974, frame cacat dan window dibuang | B2 | `b2\contoh_b2.py`, `contoh_b2b.py`, `contoh_b2c.py`, `contoh_b2d.py`, `contoh_b3.py` |
| Repetisi: jejak titik balik, 81 video, cosine, bias | B3 | `b3\contoh_rep.py`, `contoh_rep2.py`, `contoh_rep3.py`, `trace_titik_balik.py`, `trace_2_rep.py`, `trace_nyata.py`, `cek_kode_buku.py` |
| Siklus: jejak, 81 video, verifikasi 25 November | B4 | `b4\contoh_siklus.py`, `trace_siklus.py`, `siklus_vs_repetisi.py`, `verifikasi_sudut.py` |
| Layar: contoh tiga video squat | B5 | `b5\contoh_layar.py` |
| Teori siklus lawan repetisi: deret buatan, menyamakan angka, contoh tangan | B4 | `b5\dua_modul.py`, `dua_modul2.py`, `samakan.py`, `contoh_tangan.py` |
| Teks buku per halaman (pembaca PDF final) | semua | `bukulib.py` dan `buku_final_pages.json` |
| Pemeriksa otomatis berkas ini (tautan, baris, cuplikan kode) | semua | `blive\cek_bahan.py` |
