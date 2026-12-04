# Bahan Sidang: Modul 3.3.3.1 (tahap offline), bagian A1 sampai A8

Disusun 17 November 2026 dari seluruh pembahasan hari ini. Isi berkas ini:

- **A1 sampai A8** = tahap offline (pelatihan), yaitu Gambar 3.2 dan Tabel 3.4 di buku.
- **Lampiran** (paling bawah) = rumus, cara hitung singkat, dan cuplikan kode cadangan bila tautan tidak bisa diklik.

Tahap live (aplikasi, Gambar 3.3 sampai 3.5) **tidak ada di berkas ini**. Tahap live akan dibuat sebagai berkas terpisah.

Berkas ini bahan belajar pribadi dan **tidak mengubah buku**. Semua nomor halaman buku memakai **nomor cetak** (halaman PDF dikurangi 9) pada PDF final 13 November.

## Daftar isi

| Bagian | Isi | Kotak Gambar 3.2 | Buku |
|---|---|---|---|
| [A1](#a1-ekstraksi-landmark) | Ekstraksi landmark: video menjadi 33 titik per frame | 1, 2, 3, 4 | 3.3.3.1 hlm 33, Tabel 3.4 hlm 35-36 |
| [A2](#a2-pelabelan-fase-naik-dan-turun) | Pelabelan fase naik dan turun (di luar flowchart) | (sebelum kotak 5) | 2.1.3 hlm 10, 3.2.3 hlm 28-30 |
| [A3](#a3-joint-angle-11-sudut-dan-joint-coordinate) | 11 sudut sendi dan koordinat | 5 | Persamaan 1 hlm 15, Tabel L1.1 hlm 72 |
| [A4](#a4-run-dan-pembagian-training-atau-testing) | Run dan pembagian training atau testing 70:30 | 6, 7 | 3.2.5 hlm 30, Tabel 3.2 hlm 31 |
| [A5](#a5-normalisasi-min-max-pada-sudut) | Normalisasi Min-Max pada sudut | 8 | Persamaan 5 hlm 18-19 |
| [A6](#a6-sliding-window-dan-fitur-per-window) | Sliding window dan fitur per window | 9, 10 | Persamaan 2-3 hlm 17, Tabel 3.4 hlm 36 |
| [A7](#a7-koordinat-relatif-dan-flip-horizontal) | Koordinat relatif dan flip horizontal | 11, 12 | Persamaan 6-10 hlm 19-20 |
| [A8](#a8-random-forest-dan-penghitungan-akurasi) | Random Forest dan penghitungan akurasi | 13 | Tabel 4.1 hlm 47, Persamaan 11 hlm 21 |
| [Lampiran](#lampiran) | Rumus, cara hitung, cuplikan kode | | |

## Cara pakai

1. **Klik tautan biru** untuk melompat ke baris kode. Di pratinjau (Ctrl+Shift+V) cukup klik. Di teks mentah pakai Ctrl+klik. Tautan buku membuka PDF di halaman yang tepat.
2. Setiap bagian A punya urutan sama: **Pertanyaan pembuka**, **Alur**, **Masuk dan keluar**, **Kode inti** (Tujuan, kode, Urutan baca), **Tabel parameter**, **Angka nyata**, **Bukti rumus dan cara hitung**, **Tanya-jawab**, **Peta cakupan**, **Catatan istilah**.
3. **Jawaban lisan** sengaja pendek: satu kalimat paling banyak satu koma. Bacakan apa adanya atau ringkas lagi dengan kata sendiri.
4. Bila tautan tidak melompat, **cuplikan kode** di bagian yang sama (dan di Lampiran) adalah cadangannya. Nomor baris di tautan sudah dicek otomatis terhadap kode per 17 November malam.
5. Nomor baris bergeser bila kode diedit. Setelah ini **jangan mengedit berkas kode** sebelum sidang, kecuali memang disengaja.

## Penanda yang dipakai

| Penanda | Arti | Cara menjawab |
|---|---|---|
| **buku hlm N** | Ada di buku pada halaman cetak N. Klik untuk membuka PDF. | Sebut subbab dan halamannya. |
| **tidak ada di buku** | Buku tidak memuat alasannya. Yang ada hanya nilai atau kodenya. | Jawab sebagai **fakta kode**. Jangan mengarang alasan. |
| **hitungan tambahan** | Angka dihitung dari data atau model oleh skrip tambahan. Bukan angka resmi buku. | Pakai hanya bila ditanya. Angka resmi tetap yang di buku. |
| **resmi** | Angka yang tertulis di buku (Tabel 3.2, 4.1, 4.5 dan seterusnya). | Boleh dikutip langsung. |
| **belum dicoba** | Hal yang belum diuji. | Pakai rumus jawaban di bawah. |

**Rumus jawaban untuk hal yang belum dicoba:** "Itu saran yang baik untuk pengembangan lanjutan. Kami belum mencobanya. Pilihan sekarang karena (sebut alasan dari buku bila ada)." Jangan menjanjikan hasil.

## Aturan menjawab (disepakati hari ini)

1. Alasan hanya dari **buku** atau dari yang sudah kita bahas. Bila buku tidak memuat alasan, katakan **tidak ada di buku** lalu jawab sebagai fakta kode.
2. Jangan klaim **kuat**, **akurat**, **berbasis sudut**, atau **robust**. Koordinat memuat sekitar 62 sampai 76 persen kepentingan fitur (lihat [A8](#a8-random-forest-dan-penghitungan-akurasi)). Evaluasi memakai peserta yang sama di data latih dan uji (lihat [A4](#a4-run-dan-pembagian-training-atau-testing)).
3. **Rumus**: bila diminta menghitung, tunjukkan rumus buku, baris kode, lalu hitungan angka. Setiap bagian punya contoh hitung untuk **titik** dan untuk **sudut**.
4. **Tahap offline dan tahap live dipisah.** Berkas ini hanya tahap offline. Pertanyaan tentang aplikasi live dijawab dari berkas live yang dibuat terpisah. Bila pertanyaan menyentuh keduanya, jawab offline dulu lalu sebut "di aplikasi live caranya sama dan kodenya dibahas terpisah".
5. Alat label punya **tebakan otomatis**. Itu hanya saran dan pembanding. Semua label dataset **manual** (lihat [A2](#a2-pelabelan-fase-naik-dan-turun)).

## Butir yang masih menunggu konfirmasi Anda

| Butir | Di mana | Yang perlu dipastikan |
|---|---|---|
| Pelabel kedua atau pengecekan antar pelabel | [A2.17](#a2-pelabelan-fase-naik-dan-turun) | Apakah hanya satu orang yang melabel fase? Jawab sesuai kenyataan. |
| Kalimat "bila banyak data putus video itu kami ulang" | [A3.11](#a3-joint-angle-11-sudut-dan-joint-coordinate) | Itu pernyataan Anda sendiri. Pastikan memang benar sebelum diucapkan. |
| Bagian A1 | [A1](#a1-ekstraksi-landmark) | Teks A1 disusun ulang dari kode dan buku, bukan salinan kartu lama. Baca sekali dengan teliti. |
| Kalimat penutup pembuka A7 | [A7](#a7-koordinat-relatif-dan-flip-horizontal) | Klaim relatif dan flip hanya boleh disebut bersama LOPO dan varian D (Tabel 4.5), bukan "lebih akurat" saja. |

## Istilah dasar (dipakai di semua bagian)

| Istilah | Arti sederhana |
|---|---|
| Frame | Satu gambar dari video. Video 30 fps berarti 30 frame per detik. |
| Landmark | Satu titik tubuh yang ditemukan MediaPipe (33 titik: hidung, bahu, siku, lutut, dan seterusnya). |
| x, y, z, visibility | x dan y = letak titik pada gambar (0 sampai 1). z = perkiraan kedalaman. visibility = keyakinan bahwa titik itu terlihat (0 sampai 1). |
| Joint angle (sudut sendi) | Sudut yang dibentuk tiga titik, misalnya pinggul-lutut-pergelangan untuk sudut lutut. Ada 11 sudut. |
| Kelas | Satu label hasil klasifikasi, misalnya `squat_correct_concentric`. Ada 6 kelas per latihan dan 18 secara total. |
| Konsentrik, eksentrik | Fase naik (otot memendek, mengangkat) dan fase turun (otot memanjang, menahan). |
| Run | Rangkaian frame berurutan yang kelas postur dan fasenya sama (buku 3.2.5 hlm 30). |
| Window | Jendela 15 frame berurutan (0,5 detik) yang diubah menjadi **satu baris** fitur. Satu window = satu sampel untuk model. |
| Fitur | Satu angka masukan untuk model. Satu window punya 363 fitur. |
| NaN | Nilai kosong. Terjadi bila titik tidak terlihat atau tidak ada orang di frame. |
| Training, testing | Data untuk melatih model dan data untuk menguji model (target 70 persen dan 30 persen). |

## Peta data: dari video sampai model (contoh nyata)

Contoh satu video: `squat_correct_p1_left45_take01` (peserta 1, kamera diagonal kiri).

| Tahap | Keluaran | Angka pada contoh |
|---|---|---|
| [A1](#a1-ekstraksi-landmark) | CSV: 9 kolom keterangan + 132 kolom landmark | 467 frame |
| [A2](#a2-pelabelan-fase-naik-dan-turun) | + kolom `phase`, `label_source`, `class` (144 kolom) | 223 konsentrik + 194 eksentrik + 50 excluded |
| [A3](#a3-joint-angle-11-sudut-dan-joint-coordinate) | 11 sudut per frame | frame 60: lutut kiri 168,28 derajat |
| [A4](#a4-run-dan-pembagian-training-atau-testing) | Run lalu dibagi training atau testing | 9 run: 6 ke training (268 frame) + 3 ke testing (149 frame) |
| [A5](#a5-normalisasi-min-max-pada-sudut) | Sudut diubah ke skala 0 sampai 1 | 168,28 derajat menjadi 0,9168 |
| [A6](#a6-sliding-window-dan-fitur-per-window) | Window 15 frame, 165 + 132 fitur | 184 window training + 107 window testing |
| [A7](#a7-koordinat-relatif-dan-flip-horizontal) | + 66 koordinat relatif = 363 fitur; flip untuk training | semua training: 19.649 menjadi 39.298 |
| [A8](#a8-random-forest-dan-penghitungan-akurasi) | Random Forest per latihan (100 pohon) | F1 weighted 0,8818 (squat), 0,9148 (bench), 0,9545 (deadlift) |

## Perintah dari awal sampai akhir (dari README akar)

Semua dijalankan dari folder `skripsi-postur-gym` memakai PowerShell. Rujukan lengkap ada di [README.md](../../README.md).

| Langkah | Perintah | Aman dijalankan saat demo? |
|---|---|---|
| A1 ekstraksi | `venv\Scripts\python.exe client_pipeline\scripts\extract_landmarks.py <video atau folder> --out-dir <folder sementara>` | **Aman** bila `--out-dir` diarahkan ke folder sementara. Tanpa itu hasil masuk ke `client_pipeline\data\extracted_landmarks\` (CSV yang sudah ada dilewati kecuali `--force`). |
| A2 label | `venv\Scripts\python.exe src\extraction\label_phase.py <salinan csv>` | **Pakai salinan.** Alat ini menyimpan ke CSV yang dibuka. Jangan membuka berkas di `client_pipeline\data\labeled` untuk demo. |
| A4 sampai A7 dataset | `venv\Scripts\python.exe client_pipeline\scripts\build_dataset.py squat --window-sec 0.5 --coord-relative --flip-augment` | **Jangan saat demo.** Menimpa `data\windowed_features\splits` dan scaler resmi. |
| A8 latih | `venv\Scripts\python.exe client_pipeline\scripts\train_model.py squat --min-samples-leaf 4` | **Jangan saat demo.** Menimpa `models\squat_rf.pkl`. Training juga menghapus berkas scaler sementara, jadi dua kali berturut-turut tanpa build ulang akan error. |
| Aplikasi | `venv\Scripts\python.exe client_pipeline\webapp\app.py` lalu buka `http://localhost:8600` | Aman. Model dibaca ulang tiap klik Mulai Analisis. |

**Peringatan setelan produksi.** Nilai bawaan skrip **tidak sama** dengan nilai di buku. Tanpa flag, model yang keluar bukan model yang dipakai aplikasi.

| Setelan | Nilai produksi (buku) | Bawaan kode bila flag tidak diketik | Letak |
|---|---|---|---|
| Panjang window | 0,5 detik (15 frame) | 1,0 detik | [build_dataset.py:137-138](../../src/features/build_dataset.py#L137-L138) |
| Koordinat relatif | aktif (`--coord-relative`) | mati | [build_dataset.py:153-155](../../src/features/build_dataset.py#L153-L155) |
| Flip horizontal | aktif (`--flip-augment`) | mati | [build_dataset.py:156-158](../../src/features/build_dataset.py#L156-L158) |
| `min_samples_leaf` | 4 (`--min-samples-leaf 4`) | 1 | [train_model.py:71-73](../../src/training/train_model.py#L71-L73) |
| Jumlah pohon | 100 | 100 | [train_model.py:69-70](../../src/training/train_model.py#L69-L70) |
| Batas visibility | 0,6 | 0,6 | [joint_angles.py:17](../../src/features/joint_angles.py#L17) |

Berkas `*_feature_config.json` dan `*_evaluation.json` di folder `models` hanya **catatan** nilai yang dipakai saat training. Nilai aslinya ditentukan oleh perintah yang diketik.


## A1 Ekstraksi landmark

**Kotak Gambar 3.2:** 1 Input Dataset Video, 2 YOLO11n, 3 Crop, 4 MediaPipe 33 landmark. **Buku:** 3.3.3.1 [buku hlm 33](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=42), Tabel 3.4 [buku hlm 35](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=44) dan [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45), YOLO 2.2.1.1 [buku hlm 13](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=22), MediaPipe 2.2.1.2 [buku hlm 13](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=22). **Kode utama:** [extract_landmarks.py:41-104](../../client_pipeline/scripts/extract_landmarks.py#L41-L104), [yolo_detector.py:13-71](../../src/detection/yolo_detector.py#L13-L71).

> **Catatan jujur tentang bagian ini:** teks A1 disusun ulang dari kode dan buku, bukan salinan kartu lama. Baca sekali dengan teliti.

### Pertanyaan pembuka

**Dosen:** "Jelaskan cara video diubah menjadi data titik tubuh."

> **Lisan:** Setiap frame video dicari orangnya dengan YOLO11n. Kotak orang diperbesar lalu dipotong dengan rasio 9 banding 16. Potongan itu diberikan ke MediaPipe yang mengeluarkan 33 titik tubuh. Setiap titik disimpan sebagai empat angka yaitu x dan y dan z serta visibility. Hasilnya satu baris CSV untuk setiap frame.

### Alur (tahap offline)

1. Program membuka video dan membaca frame satu per satu ([extract_landmarks.py:43-66](../../client_pipeline/scripts/extract_landmarks.py#L43-L66)). Pembaca video diatur memutar otomatis sesuai tag rotasi ([io_utils.py:9-13](../../src/io_utils.py#L9-L13)).
2. Keterangan video (latihan, postur, peserta, sudut kamera, take) dibaca dari **nama berkas** ([filename_parser.py:24-57](../../src/extraction/filename_parser.py#L24-L57)).
3. Untuk setiap frame, YOLO11n mencari orang ([extract_landmarks.py:69](../../client_pipeline/scripts/extract_landmarks.py#L69)). Dipakai hanya kotak berkelas orang dengan confidence 0,7 atau lebih. Bila ada beberapa, dipilih yang confidence-nya tertinggi.
4. Kotak itu diperbesar (padding 0,75), dipaksa berbentuk 9:16, dibatasi tepi frame, lalu frame dipotong ([extract_landmarks.py:71-75](../../client_pipeline/scripts/extract_landmarks.py#L71-L75)).
5. Potongan diubah ke RGB dan diberikan ke MediaPipe (model full, satu orang, mode VIDEO) bersama waktu frame `ts_ms` ([extract_landmarks.py:77-81](../../client_pipeline/scripts/extract_landmarks.py#L77-L81)).
6. Bila ada orang: 33 titik, masing-masing x, y, z, visibility, disimpan (33 x 4 = 132 angka). Bila tidak ada orang: semua 132 kolom diisi NaN ([extract_landmarks.py:83-99](../../client_pipeline/scripts/extract_landmarks.py#L83-L99)).
7. Semua baris digabung menjadi tabel, kolom keterangan ditambahkan, lalu ditulis sebagai CSV lewat berkas sementara ([extract_landmarks.py:134-150](../../client_pipeline/scripts/extract_landmarks.py#L134-L150)).

### Masuk dan keluar

| | Isi | Contoh nyata |
|---|---|---|
| **Masuk** | Video `.mp4` dengan nama berpola `{latihan}_{postur}_p{N}_{sudut}_take{NN}.mp4` | `squat_correct_p1_left45_take01.mp4`: 1080 x 1920, 467 frame, 30,006 fps |
| **Keluar** | CSV: 9 kolom keterangan + 132 kolom landmark, satu baris per frame | 467 baris, 141 kolom. Frame 60: `left_knee_x` = 0,627518, `left_knee_y` = 0,714949, `left_knee_v` = 0,982475 |

9 kolom keterangan: `exercise, posture_class, participant_id, camera_angle, take, source_video, fps, frame_idx, timestamp_sec`. Satu video berarti satu CSV. Susunan folder CSV meniru susunan folder video ([extract_landmarks.py:107-113](../../client_pipeline/scripts/extract_landmarks.py#L107-L113)).

### Kode inti 1: mencari orang (kotak 2)

**Tujuan:** menemukan orang pada satu frame dan mengembalikan satu kotak `(x1, y1, x2, y2)`. Bila tidak ada orang yang cukup yakin, mengembalikan `None`.

**Kode:** [yolo_detector.py:20-35](../../src/detection/yolo_detector.py#L20-L35)

```python
    def detect(self, frame_bgr):
        """Cari orang dengan confidence tertinggi (minimal 0,7, Tabel 3.4); hasilnya (x1, y1, x2, y2) atau None."""
        # jalankan YOLO pada satu frame
        results = self.model.predict(frame_bgr, verbose=False)[0]
        best_box, best_conf = None, -1.0
        # simpan kotak orang dengan confidence tertinggi
        for box in results.boxes:
            cls = int(box.cls[0])
            conf = float(box.conf[0])
            if cls != COCO_PERSON_CLASS or conf < self.confidence_threshold:
                continue
            if conf > best_conf:
                best_conf = conf
                x1, y1, x2, y2 = box.xyxy[0].tolist()
                best_box = (int(x1), int(y1), int(x2), int(y2))
        return best_box
```

**Urutan baca:** (1) `self.model.predict(...)` menjalankan YOLO pada satu frame lalu `[0]` mengambil hasil frame itu. (2) `best_box, best_conf` menyimpan kotak terbaik sementara. (3) Setiap `box` dicek: bukan kelas 0 (orang) atau confidence di bawah 0,7 dilewati dengan `continue`. (4) Bila confidence lebih besar dari yang tersimpan, kotak itu menggantikannya. (5) `box.xyxy[0].tolist()` mengubah koordinat kotak menjadi daftar angka lalu dibulatkan menjadi bilangan bulat. (6) Hasil akhir: satu kotak, atau `None`.

### Kode inti 2: memperbesar kotak menjadi potongan 9:16 (kotak 3)

**Tujuan:** membuat area potong yang lebih longgar dari tubuh (supaya tangan dan kaki tidak terpotong), berbentuk 9:16 seperti video latih, dan tidak keluar dari frame.

**Kode:** [yolo_detector.py:45-71](../../src/detection/yolo_detector.py#L45-L71)

```python
def expand_bbox(bbox, padding_ratio, frame_w, frame_h, match_frame_aspect=True,
                 target_aspect_ratio=TRAINING_VIDEO_ASPECT_RATIO):
    """Perbesar kotak orang (padding 0,75), samakan rasio 9:16, dan batasi di tepi frame (Tabel 3.4)."""
    x1, y1, x2, y2 = bbox
    if padding_ratio > 0:
        # padding: tiap sisi diperlebar sebesar rasio (0,75) kali lebar atau tinggi kotak
        pad_x = int((x2 - x1) * padding_ratio)
        pad_y = int((y2 - y1) * padding_ratio)
        x1, y1, x2, y2 = x1 - pad_x, y1 - pad_y, x2 + pad_x, y2 + pad_y

    # paksa rasio akhir sama dengan video latih (9:16)
    if match_frame_aspect:
        box_w, box_h = x2 - x1, y2 - y1
        if box_w > 0 and box_h > 0:
            current_ratio = box_w / box_h
            cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
            if current_ratio < target_aspect_ratio:
                new_w = box_h * target_aspect_ratio  # terlalu kurus: lebarkan
                x1, x2 = cx - new_w / 2, cx + new_w / 2
            elif current_ratio > target_aspect_ratio:
                new_h = box_w / target_aspect_ratio  # terlalu gemuk: tinggikan
                y1, y2 = cy - new_h / 2, cy + new_h / 2

    # batasi di tepi frame
    x1, y1 = max(0, int(round(x1))), max(0, int(round(y1)))
    x2, y2 = min(frame_w, int(round(x2))), min(frame_h, int(round(y2)))
    return x1, y1, x2, y2
```

**Urutan baca:** (1) Dari kotak diambil lebar `x2 - x1` dan tinggi `y2 - y1`. (2) **Padding:** tiap sisi diperlebar sebesar 0,75 kali lebar (kiri dan kanan) atau 0,75 kali tinggi (atas dan bawah), dibulatkan ke bawah dengan `int`. (3) **Rasio:** dihitung `lebar / tinggi`. Bila lebih kecil dari 9/16 (terlalu kurus) lebarnya ditambah. Bila lebih besar (terlalu gemuk) tingginya ditambah. Titik tengah `cx, cy` tetap. (4) **Batas frame:** `max(0, ...)` dan `min(frame, ...)` memotong kotak di tepi frame. (5) Hasil: kotak `(x1, y1, x2, y2)` dalam piksel frame.

### Kode inti 3: satu putaran per frame sampai simpan (kotak 1 sampai 4)

**Tujuan:** menjalankan YOLO, crop, dan MediaPipe untuk **setiap frame** video lalu mengumpulkan hasilnya sebagai baris tabel. Inilah kode yang menghubungkan kotak 1 sampai 4 di Gambar 3.2.

**Kode:** [extract_landmarks.py:62-100](../../client_pipeline/scripts/extract_landmarks.py#L62-L100)

```python
    frame_idx = 0
    while True:
        ok, frame = cap.read()
        if not ok:
            break

        # YOLO11n: cari orang di frame ini (confidence 0,7)
        bbox = detector.detect(frame)
        pose_input = frame
        # crop: perbesar kotak orang (padding 0,75, rasio 9:16)
        if bbox:
            h, w = frame.shape[:2]
            crop_box = expand_bbox(bbox, crop_padding, w, h, target_aspect_ratio=TRAINING_VIDEO_ASPECT_RATIO)
            pose_input = frame[crop_box[1]:crop_box[3], crop_box[0]:crop_box[2]].copy()

        # MediaPipe: ambil 33 landmark dari hasil crop
        rgb = cv2.cvtColor(pose_input, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        ts_ms = int(frame_idx * 1000 / fps)
        result = landmarker.detect_for_video(mp_image, ts_ms)

        row = {
            "frame_idx": frame_idx,
            "timestamp_sec": frame_idx / fps,
        }
        # simpan x, y, z, visibility tiap landmark; kosong (NaN) bila tidak ada orang
        if bbox and result.pose_landmarks:
            lm = result.pose_landmarks[0]
            for name, p in zip(POSE_LANDMARK_NAMES, lm):
                row[f"{name}_x"] = p.x
                row[f"{name}_y"] = p.y
                row[f"{name}_z"] = p.z
                row[f"{name}_v"] = p.visibility
        else:
            for col in LANDMARK_COLUMNS:
                row[col] = float("nan")

        rows.append(row)
        frame_idx += 1
```

**Urutan baca:** (1) `while True` + `cap.read()` mengambil frame berikutnya, `if not ok: break` berhenti di akhir video. (2) `bbox = detector.detect(frame)` mencari orang. (3) `if bbox:` hanya bila orang ditemukan frame dipotong dengan `expand_bbox`, jika tidak `pose_input` tetap seluruh frame. (4) `cv2.cvtColor` mengubah BGR (urutan warna OpenCV) menjadi RGB (urutan MediaPipe). (5) `ts_ms` = nomor frame x 1000 dibagi fps = waktu frame dalam milidetik. (6) `landmarker.detect_for_video(...)` menghasilkan landmark. (7) `row = {...}` menyimpan nomor frame dan waktu. (8) `if bbox and result.pose_landmarks:` bila orang dan titik ada, `for name, p in zip(POSE_LANDMARK_NAMES, lm)` memasangkan nama titik dengan datanya lalu menyimpan `x, y, z, v`. Bila tidak, 132 kolom diisi NaN. (9) `rows.append(row)` menambahkan satu baris tabel, lalu `frame_idx += 1`.

### Tabel parameter

| Parameter | Nilai di buku | Letak di buku | Baris kode | Bawaan perintah |
|---|---|---|---|---|
| Bobot YOLO | YOLO11n pre-trained (tidak dilatih ulang) | Ruang Lingkup butir 9 [buku hlm 5](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=14) | [yolo_detector.py:6-7](../../src/detection/yolo_detector.py#L6-L7) | - |
| YOLO11n confidence | 0,7 | Tabel 3.4 [buku hlm 35](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=44) | [extract_landmarks.py:161](../../client_pipeline/scripts/extract_landmarks.py#L161) dan [yolo_detector.py:14](../../src/detection/yolo_detector.py#L14) | 0,7 |
| Kelas yang dipakai | (tidak ada di Tabel) | - | [yolo_detector.py:7](../../src/detection/yolo_detector.py#L7) dan :29 | kelas 0 = orang |
| Crop padding | 0,75 | Tabel 3.4 [buku hlm 35](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=44) | [extract_landmarks.py:162](../../client_pipeline/scripts/extract_landmarks.py#L162) dan [yolo_detector.py:49-53](../../src/detection/yolo_detector.py#L49-L53) | 0,75 |
| Crop aspect ratio | 9:16 | Tabel 3.4 [buku hlm 35](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=44) | [yolo_detector.py:9-10](../../src/detection/yolo_detector.py#L9-L10) | 0,5625 (= 1080/1920) |
| Model MediaPipe | `pose_landmarker_full` | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) | [extract_landmarks.py:54](../../client_pipeline/scripts/extract_landmarks.py#L54) | - |
| Jumlah landmark | 33 | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) | [joint_angles.py:5-15](../../src/features/joint_angles.py#L5-L15) | 33 nama |
| Jumlah orang | 1 | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) | [extract_landmarks.py:56](../../client_pipeline/scripts/extract_landmarks.py#L56) | 1 |
| Detection confidence | 0,5 | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) | [extract_landmarks.py:57](../../client_pipeline/scripts/extract_landmarks.py#L57) dan [extract_landmarks.py:158](../../client_pipeline/scripts/extract_landmarks.py#L158) | 0,5 |
| Tracking confidence | 0,5 | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) | [extract_landmarks.py:58](../../client_pipeline/scripts/extract_landmarks.py#L58) dan [extract_landmarks.py:159](../../client_pipeline/scripts/extract_landmarks.py#L159) | 0,5 |
| Mode MediaPipe | (tidak ada di buku) | - | [extract_landmarks.py:55](../../client_pipeline/scripts/extract_landmarks.py#L55) | VIDEO |
| Waktu frame | (tidak ada di buku) | - | [extract_landmarks.py:80](../../client_pipeline/scripts/extract_landmarks.py#L80) | `int(frame x 1000 / fps)` |

Catatan: YOLO bawaan (pustaka ultralytics) membuang kotak dengan confidence di bawah 0,25 lebih dulu. Kode kita lalu membuang yang di bawah 0,7. Jadi ambang efektif adalah **0,7**.

### Angka nyata

| Angka | Nilai | Sumber |
|---|---|---|
| Video latih | 81 video (27 per latihan) dari 3 peserta | buku [buku hlm 57](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=66) |
| Total frame video latih | 58.108 | hitungan tambahan |
| Rekaman | kamera belakang ponsel, 1080p, 30 fps, tripod | buku [buku hlm 28](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=37) |
| fps video latih | 29,863 sampai 30,072 | hitungan tambahan |
| Frame tanpa landmark (NaN) | 4.280 dari 58.108 (7,37%) | hitungan tambahan |
| Frame tanpa landmark pada frame yang dipakai (bukan excluded) | 824 dari 44.372 (1,86%) | hitungan tambahan |
| Contoh: `squat_correct_p1_left45_take01` | 467 frame, seluruhnya terdeteksi | hitungan tambahan |
| Uji ulang ekstraksi video contoh (17 Nov) | selisih landmark terhadap berkas resmi = 0,0; waktu sekitar 32 detik untuk video 15,6 detik | hitungan tambahan |

### Cara hitung dan bukti

**1. Kotak potong (titik).** Frame 1080 x 1920. Misal YOLO memberi kotak `(400, 700, 640, 1300)`, lebar 240 dan tinggi 600.

| Langkah | Hitungan | Hasil |
|---|---|---|
| Padding | `pad_x = int(240 x 0,75) = 180`, `pad_y = int(600 x 0,75) = 450` | `(400-180, 700-450, 640+180, 1300+450)` = `(220, 250, 820, 1750)`; lebar 600, tinggi 1500, rasio 0,4 |
| Rasio | 0,4 lebih kecil dari 0,5625 (terlalu kurus). `new_w = 1500 x 0,5625 = 843,75`; `cx = (220+820)/2 = 520` | `x1 = 520 - 421,875 = 98,125`, `x2 = 941,875` |
| Batas frame | `round` lalu `max(0,...)` dan `min(1080,1920,...)` | `(98, 250, 942, 1750)`: 844 x 1500, rasio 0,5627 |

Contoh kotak yang besar: `(400, 500, 700, 1400)` setelah padding melebihi frame, lalu dipotong di tepi menjadi `(0, 0, 1080, 1920)` yaitu **seluruh frame**. Ini terjadi pada contoh nyata kita: pada frame 60 YOLO memberi kotak `(270, 542, 866, 1725)` dengan confidence 0,89, dan potongannya menjadi seluruh frame (0, 0, 1080, 1920). Rumus buku: Tabel 3.4 (nilai). Kode: [yolo_detector.py:45-71](../../src/detection/yolo_detector.py#L45-L71). Hasil di atas dihitung dengan menjalankan fungsinya langsung.

**2. Arti x dan y (titik).** MediaPipe membagi posisi piksel dengan ukuran gambar **yang diberikan kepadanya** (yaitu potongan). Pada frame 60 hidung ada di x = 0,647792 dan y = 0,379596. Dengan potongan 1080 x 1920 berarti piksel (699,6; 728,8). Bila potongan 844 x 1500 (contoh 1), titik yang sama akan berada di piksel (546,7; 569,4) pada potongan itu.

**3. Waktu frame.** `timestamp_sec = frame / fps` dan `ts_ms = int(frame x 1000 / fps)`. Dengan fps 30,0062 frame 1 menjadi 33 ms, frame 2 menjadi 66 ms, frame 3 menjadi 99 ms, frame 60 menjadi 1999 ms (1,999585 detik). Nilainya selalu naik, yang diperlukan mode VIDEO.

**4. Sudut dari titik (pengantar A3).** Sudut belum dihitung di A1. Ia dihitung di [A3](#a3-joint-angle-11-sudut-dan-joint-coordinate) dari titik yang disimpan di sini.

### Tanya-jawab A1

| # Pertanyaan | Jawaban lisan | Bukti kode | Bukti buku |
|---|---|---|---|
| **A1.1** Kenapa memakai YOLO dulu dan tidak langsung MediaPipe? | Supaya analisis hanya berfokus pada area orang. Kotak orang menjadi masukan untuk MediaPipe. | [extract_landmarks.py:68-75](../../client_pipeline/scripts/extract_landmarks.py#L68-L75) | “difokuskan pada area yang mengandung objek manusia” ([buku hlm 13](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=22)), 2.2.1.1 |
| **A1.2** Kenapa YOLO11 dan bukan YOLOv5 seperti Ko et al.? | YOLO11n lebih baru. YOLOv5nu dipakai hanya sebagai pembanding karena Ko memakai YOLOv5. Pada uji kami waktunya mirip yaitu 27,3 dan 27,1 milidetik. Ketepatannya 97,8 persen berbanding 96,7 persen. | [yolo_detector.py:1](../../src/detection/yolo_detector.py#L1) dan [yolo_detector.py:6](../../src/detection/yolo_detector.py#L6) | Ruang Lingkup butir 13 [buku hlm 5](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=14); Tabel 4.8 [buku hlm 57](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=66) |
| **A1.3** Apakah YOLO dilatih ulang? | Tidak. Kami memakai YOLO11n yang sudah dilatih apa adanya. Kami hanya mengambil kelas orang. | [yolo_detector.py:1-7](../../src/detection/yolo_detector.py#L1-L7) | Ruang Lingkup butir 9 [buku hlm 5](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=14) |
| **A1.4** Kenapa confidence 0,7? | Buku hanya mencantumkan nilainya. Alasan angka itu tidak ada di buku. Faktanya kotak di bawah 0,7 diabaikan. Nilai lain belum kami bandingkan. | [extract_landmarks.py:161](../../client_pipeline/scripts/extract_landmarks.py#L161); [yolo_detector.py:29](../../src/detection/yolo_detector.py#L29) | Tabel 3.4 [buku hlm 35](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=44) (hanya nilai); **tidak ada di buku** untuk alasannya |
| **A1.5** Bagaimana bila ada lebih dari satu orang di frame? | Hanya satu kotak yang dipakai yaitu yang confidence-nya tertinggi. MediaPipe juga diatur untuk satu orang. | [yolo_detector.py:31-34](../../src/detection/yolo_detector.py#L31-L34); [extract_landmarks.py:56](../../client_pipeline/scripts/extract_landmarks.py#L56) | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45); cara memilih kotak **tidak ada di buku** |
| **A1.6** Apa arti padding 0,75? | Tiap sisi kotak dilebarkan sebesar 0,75 kali lebar atau tinggi kotak. Contoh: kotak 240 kali 600 piksel menjadi 600 kali 1500. | [yolo_detector.py:49-53](../../src/detection/yolo_detector.py#L49-L53) | Tabel 3.4 [buku hlm 35](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=44) (nilai); alasan angka **tidak ada di buku** |
| **A1.7** Kenapa rasio 9:16? | Rasio itu sama dengan video latih yang direkam tegak. Alasannya tidak ada di buku. Tujuannya supaya bentuk potongan tetap sama pada pelatihan dan aplikasi. | [yolo_detector.py:9-10](../../src/detection/yolo_detector.py#L9-L10); [yolo_detector.py:55-66](../../src/detection/yolo_detector.py#L55-L66) | Tabel 3.4 [buku hlm 35](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=44) (nilai); alasan **tidak ada di buku** (hanya komentar kode) |
| **A1.8** Bagaimana bila kotak melewati tepi frame? | Kotak dipotong di tepi frame. Karena itu bentuk akhirnya bisa sedikit menyimpang dari 9 banding 16. Dampaknya belum kami ukur. | [yolo_detector.py:68-71](../../src/detection/yolo_detector.py#L68-L71) | **tidak ada di buku** |
| **A1.9** Kenapa model MediaPipe `full`? | Buku hanya menyebut nama modelnya. Perbandingan dengan varian lain tidak ada di buku. Itu bisa menjadi saran pengembangan. | [extract_landmarks.py:52-60](../../client_pipeline/scripts/extract_landmarks.py#L52-L60) | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45); alasan **tidak ada di buku** |
| **A1.10** Apa saja yang disimpan untuk tiap titik? | Setiap titik punya x dan y dan z serta visibility. Jadi satu frame menghasilkan 33 kali 4 yaitu 132 angka. | {{L client_pipeline/scripts/extract_landmarks.py 88 94 ::: row[f"{name}_x"] = p.x}}; [extract_landmarks.py:23-25](../../client_pipeline/scripts/extract_landmarks.py#L23-L25) | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45); 2.2.1.2 [buku hlm 13](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=22) |
| **A1.11** Kenapa x dan y bernilai 0 sampai 1? | Itu bawaan MediaPipe. x dibagi lebar gambar dan y dibagi tinggi gambar yang diberikan ke MediaPipe. Kami menyimpannya apa adanya. | [extract_landmarks.py:88-94](../../client_pipeline/scripts/extract_landmarks.py#L88-L94) | **tidak ada di buku**; makalah Ko et al. (halaman 195836) menyebut hal yang sama |
| **A1.12** Kenapa mode VIDEO dan apa itu `ts_ms`? | Mode VIDEO membuat MediaPipe melacak orang dari frame ke frame. Karena itu ia butuh waktu tiap frame dalam milidetik yaitu nomor frame kali 1000 dibagi fps. | [extract_landmarks.py:55](../../client_pipeline/scripts/extract_landmarks.py#L55); [extract_landmarks.py:80-81](../../client_pipeline/scripts/extract_landmarks.py#L80-L81) | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) (nilai); mode VIDEO **tidak ada di buku** |
| **A1.13** Apa arti detection dan tracking confidence 0,5? | Itu dua ambang MediaPipe untuk menerima deteksi dan pelacakan orang. Nilai 0,5 sama dengan bawaan MediaPipe. | [extract_landmarks.py:57-58](../../client_pipeline/scripts/extract_landmarks.py#L57-L58); [extract_landmarks.py:158-159](../../client_pipeline/scripts/extract_landmarks.py#L158-L159) | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) |
| **A1.14** Apa yang terjadi bila tidak ada orang di satu frame? | Seluruh 132 kolom frame itu diisi NaN. Frame itu tidak dipakai membentuk sampel. | [extract_landmarks.py:95-97](../../client_pipeline/scripts/extract_landmarks.py#L95-L97); [sliding_window.py:36](../../src/features/sliding_window.py#L36) | 3.2.4 “Frame yang tidak memiliki data landmark lengkap tidak digunakan” ([buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39)) |
| **A1.15** Dari mana latihan, postur, peserta, dan sudut kamera diketahui? | Dari nama berkas video yang berpola tetap. Pola itu diperiksa dan bila salah, video dilewati dengan pesan. | [filename_parser.py:13-17](../../src/extraction/filename_parser.py#L13-L17); [extract_landmarks.py:119-123](../../client_pipeline/scripts/extract_landmarks.py#L119-L123) | 3.2.2 [buku hlm 28](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=37) (sudut kamera); pola nama **tidak ada di buku** |
| **A1.16** Kenapa video dibuka dengan putar otomatis? | Video ponsel sering tersimpan miring dengan tag rotasi. Dengan pengaturan itu frame yang dibaca sudah tegak. | [io_utils.py:9-13](../../src/io_utils.py#L9-L13) | **tidak ada di buku** |
| **A1.17** Kenapa CSV ditulis lewat berkas sementara? | Supaya berkas tidak rusak bila sedang terbuka atau program berhenti di tengah jalan. Setelah selesai berkas sementara menggantikan berkas asli. | [io_utils.py:16-29](../../src/io_utils.py#L16-L29) | **tidak ada di buku** |
| **A1.18** Apa yang terjadi bila video sudah pernah diekstrak? | Video itu dilewati. Opsi `--force` memaksa ekstraksi ulang. | [extract_landmarks.py:126-128](../../client_pipeline/scripts/extract_landmarks.py#L126-L128); [extract_landmarks.py:160](../../client_pipeline/scripts/extract_landmarks.py#L160) | **tidak ada di buku** |
| **A1.19** Data apa yang diekstrak (video, peserta, rekaman)? | 81 video dari tiga peserta di Derich Fitness Gym. Direkam dengan kamera belakang ponsel 1080p 30 fps di atas tripod. | - | 3.2.1 dan 3.2.2 [buku hlm 28](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=37); [buku hlm 57](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=66) |
| **A1.20** Apakah hasil ekstraksi bisa diulang dan sama? | Kami mengekstrak ulang satu video dan hasilnya sama persis dengan berkas yang dipakai. Lamanya sekitar 32 detik untuk video 15,6 detik. | (uji 17 Nov, hitungan tambahan) | **tidak ada di buku** |

### Peta cakupan A1

| Elemen kode atau parameter | Pertanyaan |
|---|---|
| `PersonDetector` (bobot, kelas orang, confidence 0,7, pilih tertinggi) | A1.2, A1.3, A1.4, A1.5 |
| `expand_bbox` (padding, rasio 9:16, tepi frame) | A1.6, A1.7, A1.8 |
| Opsi MediaPipe (model full, 1 orang, 0,5 dan 0,5, mode VIDEO) | A1.5, A1.9, A1.12, A1.13 |
| Putaran per frame dan `ts_ms` | A1.1, A1.12 |
| Penyimpanan x, y, z, visibility dan NaN | A1.10, A1.11, A1.14 |
| Nama berkas menjadi keterangan | A1.15 |
| `io_utils` (rotasi dan tulis aman) | A1.16, A1.17 |
| `--force`, `--out-dir`, aturan bawaan opsi | A1.18 |
| Data video dan jumlahnya | A1.19 |
| Reproduksi hasil | A1.20 |

### Catatan istilah A1

| Istilah | Arti |
|---|---|
| Bounding box (kotak) | Persegi panjang yang melingkupi satu orang pada gambar. |
| Confidence | Keyakinan YOLO bahwa kotak itu benar orang (0 sampai 1). |
| Pre-trained | Model yang sudah dilatih pihak lain dan dipakai tanpa dilatih ulang. |
| COCO | Kumpulan data umum untuk melatih YOLO. Kelas 0 pada COCO adalah orang. |
| Padding | Tambahan ruang di sekeliling kotak. |
| Rasio 9:16 | Lebar dibanding tinggi seperti video ponsel tegak (1080 kali 1920). |
| Crop | Memotong gambar sesuai kotak. |
| Visibility | Keyakinan MediaPipe bahwa titik itu terlihat, bukan tertutup. |
| Mode VIDEO | Cara memakai MediaPipe pada urutan frame, dengan pelacakan antar frame. |
| Tracking | Mengikuti orang yang sama dari satu frame ke frame berikutnya. |
| `ts_ms` | Waktu frame dalam milidetik. |
| NaN | Nilai kosong. |
| `--force`, `--out-dir` | Opsi perintah: ekstrak ulang meski CSV ada, dan folder tujuan hasil. |


## A2 Pelabelan fase naik dan turun

**Posisi:** di luar flowchart 3.3.3.1 (Gambar 3.2 mulai dari "Input Dataset Video" yang sudah berlabel). Urutan nyatanya: ekstraksi (A1), label (A2), lalu sudut (A3). **Buku:** 2.1.3 [buku hlm 10](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=19), 2.1.4 [buku hlm 10](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=19), 3.2.3 dan Tabel 3.1 [buku hlm 29](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=38), 3.2.4 [buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39), 3.2.5 [buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39). **Kode utama:** [label_phase.py:125-280](../../src/extraction/label_phase.py#L125-L280), [label_phase.py:326-396](../../src/extraction/label_phase.py#L326-L396).

Kalimat pengaman bila dosen bertanya "kenapa alat label tidak ada di flowchart": **"Pelabelan adalah bagian persiapan dataset pada Subbab 2.1.3 dan 3.2.3. Modul 3.3.3.1 mengolah dataset yang sudah berlabel."**

### Pertanyaan pembuka

**Dosen:** "Bagaimana data diberi label, oleh siapa, dan apakah ada pemeriksaan?"

> **Lisan:** Semua frame saya beri label manual dengan memutar video. Setiap frame ditandai naik atau turun atau dibuang. Kondisi postur benar atau salah sudah ditentukan saat rekaman bersama PT dan diambil dari nama berkas. Alat label punya tebakan otomatis tetapi hanya sebagai saran dan tidak pernah menjadi label dataset.

### Alur (tahap offline)

1. Alat dibuka dengan satu CSV hasil A1 ([label_phase.py:319-323](../../src/extraction/label_phase.py#L319-L323)). Alat mencari video sumbernya ([label_phase.py:91-97](../../src/extraction/label_phase.py#L91-L97)).
2. Alat menghitung **tebakan** fase dari sudut utama ([label_phase.py:347-351](../../src/extraction/label_phase.py#L347-L351)). Tebakan hanya dipakai sebagai warna awal.
3. Label manual dari sesi sebelumnya (bila ada) dimuat kembali ([label_phase.py:369-378](../../src/extraction/label_phase.py#L369-L378)).
4. Video diputar frame demi frame. Kerangka tubuh digambar di atas frame dengan warna sesuai fase ([label_phase.py:181-187](../../src/extraction/label_phase.py#L181-L187)).
5. Saya menekan tombol untuk menetapkan fase (tabel tombol di bawah). Fase itu berlaku untuk frame-frame berikutnya sampai saya menekan tombol lain ([label_phase.py:178-179](../../src/extraction/label_phase.py#L178-L179)).
6. Saya menyimpan. Tiga kolom baru ditulis: `phase`, `label_source`, `class` ([label_phase.py:287-294](../../src/extraction/label_phase.py#L287-L294)).
7. Saat membuat dataset, hanya CSV tanpa baris `auto` yang dipakai ([build_dataset.py:35-51](../../src/features/build_dataset.py#L35-L51)).

### Tombol pada alat label

| Tombol | Fungsi | Baris kode |
|---|---|---|
| **space** | Putar atau jeda. Penekanan **pertama** menandai semua frame sebelum posisi itu sebagai excluded (anggap masa persiapan). | [label_phase.py:229-242](../../src/extraction/label_phase.py#L229-L242) |
| **u** | Mulai fase **konsentrik** (naik) dari frame ini. | [label_phase.py:243-246](../../src/extraction/label_phase.py#L243-L246) |
| **d** | Mulai fase **eksentrik** (turun) dari frame ini. | [label_phase.py:247-250](../../src/extraction/label_phase.py#L247-L250) |
| **e** | Mulai **excluded** (frame dibuang). | [label_phase.py:251-254](../../src/extraction/label_phase.py#L251-L254) |
| **r** | Kembali ikut tebakan otomatis dari frame ini. | [label_phase.py:255-258](../../src/extraction/label_phase.py#L255-L258) |
| **,** dan **.** | Mundur dan maju satu frame. | [label_phase.py:259-266](../../src/extraction/label_phase.py#L259-L266) |
| **[** dan **]** | Kecepatan putar. | [label_phase.py:267-272](../../src/extraction/label_phase.py#L267-L272) |
| **s** | Simpan. | [label_phase.py:273-276](../../src/extraction/label_phase.py#L273-L276) |
| **q** atau Esc | Simpan lalu keluar. Frame yang belum diputuskan otomatis menjadi excluded. | [label_phase.py:216-228](../../src/extraction/label_phase.py#L216-L228) |

### Masuk dan keluar

| | Isi | Contoh nyata |
|---|---|---|
| **Masuk** | CSV hasil A1 (141 kolom) dan video sumbernya | `squat_correct_p1_left45_take01.csv`, 467 frame |
| **Keluar** | CSV yang sama dengan 3 kolom tambahan (144 kolom): `phase` (concentric, eccentric, excluded), `label_source` (manual atau auto), `class` | 223 konsentrik + 194 eksentrik + 50 excluded (39 di awal dan 11 di akhir); seluruhnya `manual`; `class` = `squat_correct_concentric`, `squat_correct_eccentric`, atau `excluded` |

### Kode inti 1: tombol penetapan fase (inti pelabelan manual)

**Tujuan:** menetapkan fase untuk frame yang sedang tampil dan **memeliharanya** untuk frame berikutnya. Tombol `u`, `d`, `e` memasang label, tombol `r` melepasnya. Inilah yang membuat label dataset 100 persen buatan manusia.

**Kode:** [label_phase.py:178-179](../../src/extraction/label_phase.py#L178-L179)

```python
        if active_override is not None:
            override[idx] = active_override
```

**Kode:** [label_phase.py:243-258](../../src/extraction/label_phase.py#L243-L258)

```python
        elif key == ord("u"):
            active_override = CONCENTRIC
            override[idx] = CONCENTRIC
            print(f"\n[OVERRIDE] -> UP/konsentrik mulai {fmt(idx)}")
        elif key == ord("d"):
            active_override = ECCENTRIC
            override[idx] = ECCENTRIC
            print(f"\n[OVERRIDE] -> DOWN/eksentrik mulai {fmt(idx)}")
        elif key == ord("e"):
            active_override = EXCLUDED
            override[idx] = EXCLUDED
            print(f"\n[OVERRIDE] -> EXCLUDED mulai {fmt(idx)}")
        elif key == ord("r"):
            active_override = None
            override[idx] = None
            print(f"\n[AUTO ] kembali ikut auto-detect mulai {fmt(idx)}")
```

**Urutan baca:** (1) `override[idx]` adalah daftar label manual per frame. Isinya `None` bila belum diputuskan. (2) `active_override` adalah label yang sedang "dipegang". Selama bukan `None`, setiap frame yang ditampilkan mendapat label itu (baris 178 sampai 179). (3) `elif key == ord("u")` berarti tombol u ditekan. Label pegangan menjadi `CONCENTRIC` dan frame ini langsung diberi label itu. (4) Tombol `d` dan `e` sama polanya untuk `ECCENTRIC` dan `EXCLUDED`. (5) Tombol `r` mengosongkan pegangan dan label frame ini sehingga kembali ikut tebakan.

### Kode inti 2: menyimpan label ke CSV

**Tujuan:** menggabungkan label manual dan tebakan menjadi satu kolom fase, mencatat asal tiap label, lalu menulis nama kelas lengkap.

**Kode:** [label_phase.py:283-294](../../src/extraction/label_phase.py#L283-L294)

```python
def _merge(phase_auto, override):
    return np.array([o if o is not None else a for a, o in zip(phase_auto, override)], dtype=object)


def _save_labeled_csv(df, phase, override, meta):
    out = df.copy()
    out["phase"] = phase
    out["label_source"] = ["manual" if o is not None else "auto" for o in override]
    base = out["exercise"] + "_" + out["posture_class"] + "_" + out["phase"]
    out["class"] = np.where(phase == EXCLUDED, EXCLUDED, base)
    atomic_write_csv(out, meta["csv_path"])
    print(f"  -> disimpan: {meta['csv_path']}")
```

**Urutan baca:** (1) `_merge`: untuk tiap frame, pakai label manual `o` bila ada, kalau tidak pakai tebakan `a`. (2) `out["phase"]`: kolom fase hasil gabungan. (3) `label_source`: `"manual"` bila frame itu punya label manual, kalau tidak `"auto"`. (4) `base`: gabungan teks `exercise_posture_class_phase`, misalnya `squat_correct_concentric`. (5) `np.where(phase == EXCLUDED, EXCLUDED, base)`: bila fasenya excluded, kelasnya cukup `excluded`. (6) `atomic_write_csv` menulis CSV lewat berkas sementara (lihat A1.17).

### Tebakan otomatis (bukan label, hanya saran)

**Tujuan:** memberi warna awal pada frame yang belum saya putuskan dan menjadi pembanding. **Tebakan tidak pernah menjadi label dataset**: pembuat dataset menolak CSV yang masih memuat `auto`.

**Kode:** [label_phase.py:39-49](../../src/extraction/label_phase.py#L39-L49)

```python
def find_turning_points(smoothed, fps, min_prominence_deg=DEFAULT_MIN_PROMINENCE_DEG,
                         min_distance_sec=DEFAULT_MIN_DISTANCE_SEC):
    """Cari puncak dan lembah sudut yang sudah dihaluskan (dengan prominence dan jarak minimum)."""
    values = smoothed.to_numpy()
    distance = max(1, int(min_distance_sec * fps))
    peak_idx, _ = find_peaks(values, prominence=min_prominence_deg, distance=distance)
    valley_idx, _ = find_peaks(-values, prominence=min_prominence_deg, distance=distance)
    points = sorted(
        [(int(i), "peak") for i in peak_idx] + [(int(i), "valley") for i in valley_idx]
    )
    return points
```

**Kode:** [label_phase.py:52-81](../../src/extraction/label_phase.py#L52-L81)

```python
def compute_auto_phase(df, exercise, smooth_window=5, fps=30.0,
                        min_prominence_deg=DEFAULT_MIN_PROMINENCE_DEG,
                        min_distance_sec=DEFAULT_MIN_DISTANCE_SEC):
    """Tebak fase tiap segmen antar titik balik: naik = konsentrik, turun = eksentrik."""
    primary = df.apply(lambda row: primary_angle_for_frame(row, exercise), axis=1)
    smoothed = primary.rolling(smooth_window, center=True, min_periods=1).mean()
    smoothed = smoothed.interpolate(limit_direction="both")

    n = len(smoothed)
    turning_points = find_turning_points(smoothed, fps, min_prominence_deg, min_distance_sec)
    phase = np.empty(n, dtype=object)

    if not turning_points:
        # tidak ada titik balik jelas: pakai arah tren keseluruhan
        phase[:] = CONCENTRIC if smoothed.iloc[-1] >= smoothed.iloc[0] else ECCENTRIC
        return primary, phase, smoothed

    # sebelum titik balik pertama: menuju titik itu
    first_idx, first_kind = turning_points[0]
    phase[: first_idx + 1] = CONCENTRIC if first_kind == "peak" else ECCENTRIC

    # antar titik balik: menjauhi titik balik di awal segmen
    for (idx_a, kind_a), (idx_b, _kind_b) in zip(turning_points, turning_points[1:]):
        phase[idx_a: idx_b + 1] = CONCENTRIC if kind_a == "valley" else ECCENTRIC

    # setelah titik balik terakhir: menjauhi titik itu
    last_idx, last_kind = turning_points[-1]
    phase[last_idx:] = CONCENTRIC if last_kind == "valley" else ECCENTRIC

    return primary, phase, smoothed
```

**Urutan baca:** (1) `primary`: sudut utama tiap frame (squat lutut, bench siku, deadlift pinggul; rata-rata kiri dan kanan). (2) `smoothed`: dirata-ratakan 5 frame (jendela tengah) lalu bagian kosong diisi interpolasi. (3) `find_peaks(values, prominence=40, distance=...)` mencari **puncak** (sudut terbesar = posisi atas). `find_peaks(-values, ...)` mencari **lembah** (sudut terkecil = posisi bawah). Puncak harus menonjol minimal 40 derajat dan dua titik balik berjarak minimal 0,8 detik. (4) Frame sebelum titik balik pertama, antar titik balik, dan sesudah titik balik terakhir diberi fase: lembah ke puncak = naik (konsentrik), puncak ke lembah = turun (eksentrik).


### Kerangka (skeleton) pada alat label

Kerangka hanyalah **tampilan**. Ia tidak mengubah fitur. Kodenya: [skeleton_draw.py:18-32](../../src/features/skeleton_draw.py#L18-L32) (daftar garis), [skeleton_draw.py:41-50](../../src/features/skeleton_draw.py#L41-L50) (titik ke piksel), [skeleton_draw.py:53-73](../../src/features/skeleton_draw.py#L53-L73) (menggambar).

- **17 titik badan** (hidung, bahu, siku, pergelangan tangan, pinggul, lutut, pergelangan kaki, tumit, ujung kaki) dan **20 garis** penghubung.
- Sebuah titik digambar hanya bila `visibility` 0,6 atau lebih, sama dengan batas yang dipakai fitur ([skeleton_draw.py:34-38](../../src/features/skeleton_draw.py#L34-L38)). Jadi titik yang hilang pada gambar berarti sudutnya nanti NaN.
- Piksel = `x` dikali lebar frame dan `y` dikali tinggi frame ([skeleton_draw.py:49](../../src/features/skeleton_draw.py#L49)).
- Di aplikasi live kerangka digambar dengan aturan yang sama (garis hijau, titik merah). Detailnya dibahas di berkas live yang terpisah.

### Tabel parameter

| Parameter | Nilai | Letak di buku | Baris kode |
|---|---|---|---|
| Sudut utama per latihan | squat: lutut; bench: siku; deadlift: pinggul | 3.3.3.3 [buku hlm 39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=48) | [joint_angles.py:76-81](../../src/features/joint_angles.py#L76-L81) |
| Haluskan tebakan | rata-rata 5 frame | **tidak ada di buku** (alat label) | [label_phase.py:310-311](../../src/extraction/label_phase.py#L310-L311) |
| Prominence titik balik | 40 derajat | **tidak ada di buku** (bukan Tabel 3.6 yang 12, 12, 14) | [label_phase.py:29](../../src/extraction/label_phase.py#L29), [label_phase.py:312-313](../../src/extraction/label_phase.py#L312-L313) |
| Jarak titik balik | 0,8 detik | **tidak ada di buku** | [label_phase.py:30](../../src/extraction/label_phase.py#L30), [label_phase.py:314-315](../../src/extraction/label_phase.py#L314-L315) |
| Batas visibility | 0,6 | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) | [joint_angles.py:17](../../src/features/joint_angles.py#L17) |
| Nama fase | concentric, eccentric, excluded | Tabel 3.1 [buku hlm 29](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=38) | [label_phase.py:24-26](../../src/extraction/label_phase.py#L24-L26) |
| Nama kelas | `latihan_postur_fase` | Tabel 3.1 [buku hlm 29](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=38) | [label_phase.py:291-292](../../src/extraction/label_phase.py#L291-L292) |
| Potong waktu (opsional) | `--start-sec`, `--end-sec` | **tidak ada di buku** | [label_phase.py:301-304](../../src/extraction/label_phase.py#L301-L304), [label_phase.py:100-115](../../src/extraction/label_phase.py#L100-L115) |
| Hanya tebakan (opsional) | `--auto-only` (hasilnya `label_source` = auto, **ditolak** pembuat dataset) | **tidak ada di buku** | [label_phase.py:299-300](../../src/extraction/label_phase.py#L299-L300) |

### Angka nyata

| Angka | Nilai | Sumber |
|---|---|---|
| Frame berlabel dari 81 video | 58.108 = 24.508 konsentrik + 19.864 eksentrik + 13.736 excluded | hitungan tambahan |
| Excluded | 7.672 di awal, 6.063 di akhir, 1 di tengah (`benchpress_headbacklift_p2_front_take01`) | hitungan tambahan |
| Sumber label | 58.108 dari 58.108 frame = `manual` (100 persen) | hitungan tambahan |
| Contoh `squat_correct_p1_left45` | 467 frame = 223 konsentrik + 194 eksentrik + 50 excluded (39 awal + 11 akhir) | hitungan tambahan |
| Panjang 9 segmen contoh | 31, 43, 48, 51, 48, 50, 44, 50, 52 frame | hitungan tambahan |
| Titik balik tebakan (contoh) | frame 60, 107, 148, 203, 249, 291, 340, 395 | hitungan tambahan |
| Batas manual (contoh) | frame 70, 113, 161, 212, 260, 310, 354, 404 | hitungan tambahan |
| Kecocokan tebakan pada contoh | 326 dari 417 frame berlabel = 78,2 persen | hitungan tambahan |
| Kecocokan tebakan pada seluruh video | 26.768 dari 44.372 frame berlabel = 60,3 persen | hitungan tambahan |
| Jumlah kelas | 18 (3 latihan x 3 postur x 2 fase) | buku Tabel 3.1 [buku hlm 29](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=38) |

### Cara hitung dan bukti

**1. Tebakan fase (pada contoh nyata).** Sudut utama squat = rata-rata lutut kiri dan kanan. Pada frame 60 nilainya 171,86 derajat (puncak, posisi berdiri). Pada frame 107 nilainya 99,02 derajat (lembah, posisi bawah). Setelah dihaluskan 5 frame: 171,85 dan 99,78.

| Segmen (frame) | Tebakan | Alasan | Batas manual saya | Selisih |
|---|---|---|---|---|
| 0 sampai 60 | konsentrik | sebelum titik balik pertama (puncak): menuju puncak = naik | 39 sampai 69 konsentrik | - |
| 60 sampai 107 | eksentrik | puncak ke lembah = turun | 70 sampai 112 eksentrik | 70 - 60 = 10 |
| 107 sampai 148 | konsentrik | lembah ke puncak = naik | 113 sampai 160 konsentrik | 113 - 107 = 6 |
| 148 sampai 203 | eksentrik | puncak ke lembah | 161 sampai 211 eksentrik | 161 - 148 = 13 |
| 203 sampai 249 | konsentrik | lembah ke puncak | 212 sampai 259 konsentrik | 212 - 203 = 9 |
| 249 sampai 291 | eksentrik | puncak ke lembah | 260 sampai 309 eksentrik | 260 - 249 = 11 |
| 291 sampai 340 | konsentrik | lembah ke puncak | 310 sampai 353 konsentrik | 310 - 291 = 19 |
| 340 sampai 395 | eksentrik | puncak ke lembah | 354 sampai 403 eksentrik | 354 - 340 = 14 |
| 395 sampai 466 | konsentrik | setelah lembah terakhir: menjauhi lembah = naik | 404 sampai 455 konsentrik | 404 - 395 = 9 |

Jumlah selisih = 10 + 6 + 13 + 9 + 11 + 19 + 14 + 9 = **91 frame beda**. Frame berlabel manual = 467 - 50 = 417. Cocok = 417 - 91 = **326** sehingga 326 / 417 = 78,2 persen. Batas manual jatuh 6 sampai 19 frame sesudah titik ekstrem tebakan. Frame 0 sampai 38 dan 456 sampai 466 saya buang (excluded).

**2. Penghalusan 5 frame.** Nilai halus frame i = rata-rata sudut frame i-2 sampai i+2. Contoh: sudut mentah 168, 170, 172, 171, 169 dirata-ratakan menjadi (168 + 170 + 172 + 171 + 169) / 5 = **170,0**. Di tepi video jendelanya lebih pendek (`min_periods=1`).

**3. Jarak minimum.** `distance = int(0,8 x fps)` = int(0,8 x 30,006) = **24 frame**. Dua titik balik yang lebih rapat dari 24 frame tidak dihitung dua kali.

**4. Titik dan sudut.** A2 tidak membentuk rumus baru. Sudut utama dihitung dengan Persamaan 1 (lihat [A3](#a3-joint-angle-11-sudut-dan-joint-coordinate)).

### Tanya-jawab A2

| # Pertanyaan | Jawaban lisan | Bukti kode | Bukti buku |
|---|---|---|---|
| **A2.1** Siapa yang melabel dan bagaimana caranya? | Saya melabel semua frame secara manual. Caranya memutar video lalu menekan tombol naik atau turun atau buang pada tiap bagian gerakan. | [label_phase.py:216-276](../../src/extraction/label_phase.py#L216-L276); [build_dataset.py:35-51](../../src/features/build_dataset.py#L35-L51) | “data diberikan label secara manual” ([buku hlm 10](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=19)) (2.1.3) |
| **A2.2** Apa saja yang dilabel? | Yang saya label hanya fasenya yaitu naik atau turun atau dibuang. Kondisi postur benar atau salah diambil dari nama berkas karena PT sudah mengatur gerakan saat rekaman. | [label_phase.py:289-292](../../src/extraction/label_phase.py#L289-L292); [filename_parser.py:7-11](../../src/extraction/filename_parser.py#L7-L11) | 2.1.3 [buku hlm 10](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=19); 3.2.4 “Personal Trainer (PT) membantu memastikan gerakan yang dilakukan sesuai” ([buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39)) |
| **A2.3** Apa itu konsentrik dan eksentrik, dan di mana titik baliknya? | Konsentrik adalah fase naik dan eksentrik adalah fase turun. Titik balik adalah posisi paling atas dan paling bawah gerakan. | [label_phase.py:24-26](../../src/extraction/label_phase.py#L24-L26); [label_phase.py:243-250](../../src/extraction/label_phase.py#L243-L250) | Tabel 3.1 [buku hlm 29](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=38) dan [buku hlm 29](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=38) |
| **A2.4** Kenapa ada tebakan otomatis dan apakah dipakai? | Tebakan hanya saran dan pembanding. Ia tidak pernah menjadi label dataset karena pembuat dataset menolak berkas yang masih memuat label otomatis. | [label_phase.py:347-351](../../src/extraction/label_phase.py#L347-L351); [build_dataset.py:46-49](../../src/features/build_dataset.py#L46-L49) | **tidak ada di buku** |
| **A2.5** Bagaimana tebakan bekerja (bila ditanya)? | Sudut utama dihaluskan lima frame lalu dicari puncak dan lembahnya. Dari lembah ke puncak ditebak naik dan dari puncak ke lembah ditebak turun. | [label_phase.py:52-81](../../src/extraction/label_phase.py#L52-L81); [label_phase.py:39-49](../../src/extraction/label_phase.py#L39-L49) | **tidak ada di buku** |
| **A2.6** Seberapa cocok tebakan dengan label manual? | Pada video contoh cocok 326 dari 417 frame yaitu 78,2 persen. Pada seluruh 81 video cocok sekitar 60 persen. Batas manual pada contoh jatuh 6 sampai 19 frame sesudah titik ekstrem tebakan. | [migrate_labels.py:24-35](../../client_pipeline/scripts/migrate_labels.py#L24-L35) | hitungan tambahan; **tidak ada di buku** |
| **A2.7** Apa itu excluded dan kenapa ada? | Excluded adalah frame yang tidak dipakai untuk melatih misalnya masa persiapan di awal dan bagian setelah gerakan selesai. Frame itu tidak ikut membentuk run. | [label_phase.py:26](../../src/extraction/label_phase.py#L26); [sliding_window.py:36](../../src/features/sliding_window.py#L36) | **tidak ada di buku** |
| **A2.8** Apa fungsi tombol r? | Tombol r melepas label manual dari frame itu sehingga kembali ikut tebakan. Hasil yang masih mengikuti tebakan tidak diterima pembuat dataset. | [label_phase.py:255-258](../../src/extraction/label_phase.py#L255-L258) | **tidak ada di buku** |
| **A2.9** Kenapa space pertama membuang frame sebelumnya? | Bagian sebelum gerakan dianggap persiapan. Jadi frame sebelum posisi space pertama otomatis menjadi excluded. Saya menggeser dulu ke awal gerakan baru menekan space. | [label_phase.py:229-242](../../src/extraction/label_phase.py#L229-L242); [label_phase.py:153-160](../../src/extraction/label_phase.py#L153-L160) | **tidak ada di buku** |
| **A2.10** Apa yang terjadi bila keluar dengan q sebelum selesai? | Frame yang belum saya putuskan otomatis menjadi excluded. Jadi hanya frame yang benar-benar saya label yang menjadi kelas nyata. | [label_phase.py:216-228](../../src/extraction/label_phase.py#L216-L228) | **tidak ada di buku** |
| **A2.11** Apakah pelabelan bisa dilanjutkan di lain waktu? | Bisa. Label manual dari sesi sebelumnya dimuat kembali saat CSV dibuka lagi. | [label_phase.py:369-378](../../src/extraction/label_phase.py#L369-L378) | **tidak ada di buku** |
| **A2.12** Kenapa buku menulis label dulu tetapi ekstraksi berjalan lebih dulu? | Label sebenarnya milik frame video. CSV hanya alat bantu supaya kerangka dan sudut bisa terlihat saat melabel. Pelabelan adalah bagian persiapan dataset. | [label_phase.py:319-323](../../src/extraction/label_phase.py#L319-L323); [label_phase.py:382-391](../../src/extraction/label_phase.py#L382-L391) | 2.1.3 dan 2.1.4 [buku hlm 10](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=19); 3.2.3 [buku hlm 28](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=37) |
| **A2.13** Standar pelabelan mengikuti siapa? | Mengikuti Ko et al. yang melabel postur secara manual dengan menonton video. Bedanya kami menandai rentang fase karena window butuh urutan frame. | - | 3.2.3 “Pemilihan kelas mengacu pada Ko et al. (2024)” ([buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39)); cara label manual ada di makalah Ko (halaman 195836 dan 195839), bukan di kalimat buku |
| **A2.14** Apakah label dibuat ulang saat landmark diekstrak ulang? | Tidak. Label disalin per nomor frame ke hasil ekstraksi baru. Jumlah dan urutan frame sama pada seluruh 81 video. | [migrate_labels.py:64-72](../../client_pipeline/scripts/migrate_labels.py#L64-L72) | **tidak ada di buku** (README akar) |
| **A2.15** Bagaimana dijamin hanya label manual yang dipakai? | Pembuat dataset hanya menerima CSV yang tidak punya satu pun baris berlabel otomatis. | [build_dataset.py:35-51](../../src/features/build_dataset.py#L35-L51) | **tidak ada di buku** |
| **A2.16** Siapa yang menentukan 18 kelas? | Satu kelas adalah satu kombinasi latihan dan kondisi postur dan fase. Pemilihan kelas mengacu pada Ko et al. dengan penyesuaian hasil diskusi bersama PT. | [filename_parser.py:7-11](../../src/extraction/filename_parser.py#L7-L11); [label_phase.py:291-292](../../src/extraction/label_phase.py#L291-L292) | 3.2.3 “Setiap kombinasi jenis latihan, kondisi postur, dan fase gerakan menjadi satu kelas” ([buku hlm 29](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=38)); “berdasarkan hasil diskusi bersama Personal Trainer (PT)” ([buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39)) |
| **A2.17** Apakah ada pelabel kedua atau pengecekan antar pelabel? | **MENUNGGU KONFIRMASI ANDA.** Bila hanya satu orang yang melabel fase, jawab apa adanya yaitu satu pelabel. Kondisi postur divalidasi PT saat rekaman dan kesepakatan antar pelabel belum diukur. | - | 3.2.4 [buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39) (validasi PT); pelabel kedua **tidak ada di buku** |
| **A2.18** Berapa banyak data hasil label? | Dari 81 video ada 58.108 frame yaitu 24.508 konsentrik dan 19.864 eksentrik dan 13.736 excluded. | - | hitungan tambahan |
| **A2.19** Kenapa alat label tidak ada di buku? | Pelabelan adalah bagian persiapan dataset pada Subbab 2.1.3 dan 3.2.3. Modul 3.3.3.1 mengolah dataset yang sudah berlabel. Alat bantunya memang tidak dibahas rinci. | - | 2.1.3 [buku hlm 10](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=19); 3.2.3 [buku hlm 28](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=37) |
| **A2.20** Apa itu `argparse` dan bila opsi tidak diketik? | Perintah menerima opsi dari terminal. Bila opsi tidak diketik maka dipakai nilai bawaan yang tertulis pada definisi opsi. Bila diketik maka nilai ketikan yang menang. | [label_phase.py:297-316](../../src/extraction/label_phase.py#L297-L316); [extract_landmarks.py:154-163](../../client_pipeline/scripts/extract_landmarks.py#L154-L163) | **tidak ada di buku** |
| **A2.21** Bagaimana dengan frame yang titiknya hilang saat melabel? | Alat memberi peringatan jumlah frame yang sudut utamanya kosong. Frame itu tetap bisa dilabel tetapi nanti tidak ikut membentuk run. | [label_phase.py:364-365](../../src/extraction/label_phase.py#L364-L365); [sliding_window.py:33-52](../../src/features/sliding_window.py#L33-L52) | 3.2.4 “Frame yang tidak memiliki data landmark lengkap tidak digunakan” ([buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39)) |
| **A2.22** Kenapa kerangka di alat label dan di aplikasi sama? | Garis dan titiknya memakai daftar yang sama. Titik hanya digambar bila visibility 0,6 atau lebih jadi titik yang hilang pada gambar akan menjadi NaN. | [skeleton_draw.py:18-38](../../src/features/skeleton_draw.py#L18-L38); [crop.js:34-41](../../client_pipeline/webapp/frontend/crop.js#L34-L41) | Ruang Lingkup butir 15 [buku hlm 5](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=14) |
| **A2.23** Apakah kerangka alat label tepat pada video yang dipotong? | Label saya buat pada ekstraksi pertama yang tanpa crop jadi kerangka tepat di atas orang. Untuk video baru yang dipotong lebih kecil dari frame, posisi gambar perlu disesuaikan dan itu belum dikerjakan. | [skeleton_draw.py:49](../../src/features/skeleton_draw.py#L49); [extract_landmarks.py:46-48](../../src/extraction/extract_landmarks.py#L46-L48) | **tidak ada di buku** |

### Peta cakupan A2

| Elemen kode atau parameter | Pertanyaan |
|---|---|
| Tombol u, d, e, r dan fase pegangan | A2.1, A2.3, A2.8 |
| Space pertama dan q (aturan otomatis) | A2.9, A2.10 |
| Simpan: `phase`, `label_source`, `class` | A2.2, A2.16 |
| Tebakan (`compute_auto_phase`, `find_turning_points`) | A2.4, A2.5, A2.6 |
| Excluded dan run | A2.7, A2.21 |
| Resume | A2.11 |
| Urutan ekstraksi dan label | A2.12, A2.19 |
| Standar Ko et al. | A2.13 |
| Migrasi label | A2.14 |
| Penolakan label otomatis | A2.4, A2.15 |
| Pelabel kedua | A2.17 |
| Jumlah data label | A2.18 |
| `argparse` dan opsi | A2.20 |
| Kerangka | A2.22, A2.23 |

### Catatan istilah A2

| Istilah | Arti |
|---|---|
| Label manual | Kelas yang saya tetapkan sendiri dengan menekan tombol. |
| Override | Label manual yang menimpa tebakan pada satu frame. |
| Tebakan atau auto | Perkiraan fase oleh program. Hanya saran. |
| Draft | Hasil tebakan yang belum diperiksa. |
| Titik balik | Posisi paling atas atau paling bawah gerakan, tempat arah berbalik. |
| Puncak dan lembah | Puncak = sudut terbesar (berdiri atau lengan lurus). Lembah = sudut terkecil (posisi bawah). |
| Prominence | Seberapa menonjol sebuah puncak atau lembah dibanding sekitarnya (dalam derajat). |
| Rata-rata bergerak | Menghaluskan grafik dengan merata-ratakan beberapa frame bertetangga. |
| Excluded | Frame yang dibuang dan tidak dipakai melatih. |
| Resume | Melanjutkan label dari sesi sebelumnya. |
| Skeleton (kerangka) | Gambar garis dan titik tubuh di atas video. |
| Parser | Bagian program yang membaca opsi atau nama berkas. |
| Default atau nilai bawaan | Nilai yang dipakai bila opsi tidak diketik. |


## A3 Joint angle (11 sudut) dan joint coordinate

**Kotak Gambar 3.2:** 5 Pembentukan Joint Angle dan Joint Coordinate. **Buku:** Persamaan (1) [buku hlm 15](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=24), 11 sudut [buku hlm 16](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=25), Tabel L1.1 [buku hlm 72](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=81), Kode L2.1 [buku hlm 73](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=82), alasan 2D [buku hlm 14](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=23), Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45). **Kode utama:** [joint_angles.py:84-97](../../src/features/joint_angles.py#L84-L97), [joint_angles.py:117-142](../../src/features/joint_angles.py#L117-L142).

### Pertanyaan pembuka

**Dosen:** "Bagaimana sudut sendi dihitung dari titik landmark?"

> **Lisan:** Untuk setiap sendi dipilih tiga titik dengan titik tengahnya sebagai sudut. Dari titik tengah dibuat dua vektor ke dua titik lainnya. Sudutnya adalah arccos dari hasil kali titik kedua vektor dibagi panjang keduanya lalu diubah ke derajat. Titik hanya dipakai bila visibility-nya 0,6 atau lebih.

### Alur (tahap offline)

1. Untuk satu frame, baca 33 titik dari CSV ([sliding_window.py:14-30](../../src/features/sliding_window.py#L14-L30)).
2. Untuk tiap sudut, ambil tiga titiknya dari daftar ([joint_angles.py:20-31](../../src/features/joint_angles.py#L20-L31)).
3. Cek visibility ketiga titik. Bila ada yang di bawah 0,6 atau kosong, sudut itu NaN ([joint_angles.py:121-128](../../src/features/joint_angles.py#L121-L128)).
4. Bila lolos, hitung sudut dengan Persamaan 1 ([joint_angles.py:84-97](../../src/features/joint_angles.py#L84-L97)). Hanya x dan y yang dipakai.
5. Sudut leher = rata-rata dua sudut (kiri dan kanan). Bila satu sisi gagal cukup sisi lainnya ([joint_angles.py:130-141](../../src/features/joint_angles.py#L130-L141)).
6. Frame dianggap **usable** bila minimal satu dari 11 sudut terisi ([joint_angles.py:145-150](../../src/features/joint_angles.py#L145-L150)). Koordinat mentah 33 titik ikut disalin ke tabel yang sama untuk dipakai di A6.

### Masuk dan keluar

| | Isi | Contoh nyata (squat p1 left45, frame 60) |
|---|---|---|
| **Masuk** | 33 titik x 4 angka (x, y, z, visibility) satu frame | pinggul kiri (0,621440; 0,606766), lutut kiri (0,627518; 0,714949), pergelangan kiri (0,613172; 0,810936) |
| **Keluar** | 11 sudut (derajat) + penanda usable + koordinat mentah | lutut kiri **168,283926** derajat, lutut kanan 175,431075, leher 28,481408; usable = benar |

Sebelas sudut pada frame 60 (kiri dan kanan): siku 125,239342 dan 94,288558; bahu 80,769553 dan 76,492304; pinggul 169,216865 dan 149,614767; lutut 168,283926 dan 175,431075; pergelangan kaki 138,613795 dan 166,570461; leher 28,481408.

### Kode inti 1: Persamaan 1, sudut di titik tengah

**Tujuan:** menghitung satu sudut dari tiga titik. Inilah rumus buku (Persamaan 1) dalam bentuk kode, dan baris-barisnya sama dengan Kode L2.1 di Lampiran 2 buku.

**Kode:** [joint_angles.py:84-97](../../src/features/joint_angles.py#L84-L97)

```python
def calculate_angle(a, b, c):
    """Persamaan 1: sudut di titik b (derajat) dari arccos hasil kali titik BA dan BC."""
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    c = np.asarray(c, dtype=float)
    # BA dan BC: vektor dari titik sudut b ke titik a dan c
    ba = a - b
    bc = c - b
    denom = np.linalg.norm(ba) * np.linalg.norm(bc)
    if denom == 0:
        return np.nan
    # cos sudut, dibatasi -1 sampai 1 supaya arccos aman
    cosine = np.clip(np.dot(ba, bc) / denom, -1.0, 1.0)
    return float(np.degrees(np.arccos(cosine)))
```

**Urutan baca:** (1) `a, b, c` adalah tiga titik dan **b adalah titik sudutnya**. (2) `ba = a - b` dan `bc = c - b` adalah dua vektor yang keluar dari b. (3) `denom` = panjang `ba` kali panjang `bc`. Bila nol (dua titik sama) hasilnya NaN. (4) `np.dot(ba, bc) / denom` adalah cosinus sudutnya. `np.clip(..., -1.0, 1.0)` menahan nilainya di rentang yang boleh diterima arccos bila ada pembulatan. (5) `np.arccos` memberi sudut dalam radian dan `np.degrees` mengubahnya ke derajat.

### Kode inti 2: sebelas sudut satu frame

**Tujuan:** menghitung semua 11 sudut satu frame dan menolak sudut yang titiknya kurang terlihat.

**Kode:** [joint_angles.py:117-142](../../src/features/joint_angles.py#L117-L142)

```python
def compute_joint_angles(row, visibility_threshold=VISIBILITY_THRESHOLD, use_z=False):
    """Hitung 11 sudut satu frame; sudut jadi NaN bila salah satu dari tiga titiknya visibility < 0,6."""
    angles = {}
    # sepuluh sudut sendi: dihitung bila ketiga titiknya visibility >= 0,6
    for angle_name, (a_name, b_name, c_name) in JOINT_ANGLE_TRIPLES.items():
        triple_ok = all(landmark_visibility(row, n) >= visibility_threshold
                         for n in (a_name, b_name, c_name))
        angles[angle_name] = (
            calculate_angle(landmark_point(row, a_name, use_z), landmark_point(row, b_name, use_z),
                             landmark_point(row, c_name, use_z))
            if triple_ok else np.nan
        )

    # sudut leher: dua tiga-titik (kiri dan kanan)
    neck_values = []
    for a_name, b_name, c_name in NECK_ANGLE_TRIPLES:
        triple_ok = all(landmark_visibility(row, n) >= visibility_threshold
                         for n in (a_name, b_name, c_name))
        neck_values.append(
            calculate_angle(landmark_point(row, a_name, use_z), landmark_point(row, b_name, use_z),
                             landmark_point(row, c_name, use_z))
            if triple_ok else np.nan
        )
    # rata-rata sisi yang terbaca (satu sisi cukup)
    angles["neck_angle"] = float(np.nanmean(neck_values)) if not all(np.isnan(v) for v in neck_values) else np.nan
    return angles
```

**Urutan baca:** (1) `for angle_name, (a_name, b_name, c_name) in JOINT_ANGLE_TRIPLES.items()` mengulang sepuluh sudut sendi, tiap sudut dengan nama tiga titiknya. (2) `triple_ok = all(... >= visibility_threshold for n in (...))` bernilai benar hanya bila **ketiga** titik punya visibility 0,6 atau lebih. (3) `X if kondisi else Y`: bila `triple_ok` benar dihitung dengan `calculate_angle`, kalau tidak `np.nan`. (4) Blok kedua menghitung sudut leher dari dua tiga-titik lalu merata-ratakan yang terbaca (`np.nanmean`). (5) Hasilnya `angles` berisi 11 nilai.

### Daftar 11 sudut dan titiknya

| Sudut | Titik A | Titik B (sudutnya) | Titik C |
|---|---|---|---|
| leher (rata-rata dua) | bahu kiri atau kanan | hidung | pinggul kiri atau kanan |
| siku kiri, kanan | bahu | siku | pergelangan tangan |
| bahu kiri, kanan | siku | bahu | pinggul |
| pinggul kiri, kanan | bahu | pinggul | lutut |
| lutut kiri, kanan | pinggul | lutut | pergelangan kaki |
| pergelangan kaki kiri, kanan | lutut | pergelangan kaki | tumit |

Daftarnya di [joint_angles.py:20-36](../../src/features/joint_angles.py#L20-L36) dan sama dengan Tabel L1.1 [buku hlm 72](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=81) di buku (diadaptasi dari Ko et al.).

### Tabel parameter

| Parameter | Nilai di buku | Letak di buku | Baris kode | Bawaan |
|---|---|---|---|---|
| Jumlah sudut | 11 | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) | [joint_angles.py:38](../../src/features/joint_angles.py#L38) | 11 |
| Batas visibility | 0,6 | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45); 3.3.3.1 [buku hlm 33](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=42) | [joint_angles.py:17](../../src/features/joint_angles.py#L17) | 0,6 |
| Dimensi titik | x dan y saja (2D) | 2.2.2.1 [buku hlm 14](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=23) | [joint_angles.py:108-110](../../src/features/joint_angles.py#L108-L110) | `use_z=False` |
| Daftar tiga titik | Tabel L1.1 | [buku hlm 72](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=81) | [joint_angles.py:20-36](../../src/features/joint_angles.py#L20-L36) | - |
| Sudut leher | rata-rata kiri dan kanan, satu sisi cukup | [buku hlm 72](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=81) | [joint_angles.py:130-141](../../src/features/joint_angles.py#L130-L141) | - |
| Frame usable | minimal satu sudut terisi | 3.2.4 [buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39) | [joint_angles.py:145-150](../../src/features/joint_angles.py#L145-L150) | - |
| Sudut utama latihan | squat lutut, bench siku, deadlift pinggul | 3.3.3.3 [buku hlm 39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=48) | [joint_angles.py:76-81](../../src/features/joint_angles.py#L76-L81) dan [joint_angles.py:153-175](../../src/features/joint_angles.py#L153-L175) | - |

### Angka nyata

| Angka | Nilai | Sumber |
|---|---|---|
| Frame bukan-excluded (dipakai) | 44.372 dari 58.108 | hitungan tambahan |
| Frame yang kesebelas sudutnya terisi | 90,41 persen | hitungan tambahan |
| Frame dengan minimal satu sudut terisi (usable) | 98,14 persen; 824 frame tanpa satu sudut pun (landmark kosong) | hitungan tambahan |
| Persentase terisi per sudut | 95,03 sampai 98,14 persen | hitungan tambahan |
| Per kamera (kesebelas sudut terisi) | front 89,85; left45 88,87; right45 92,38 persen | hitungan tambahan |
| Per latihan (kesebelas sudut terisi) | squat 87,64; deadlift 89,91; bench 94,51 persen | hitungan tambahan |
| Contoh satu sudut kosong | `squat_backbend_p1_front` frame 0: `left_ankle_angle` kosong karena visibility tumit kiri 0,514 (lutut 0,974 dan pergelangan 0,966 baik) | hitungan tambahan |

Angka persentase di atas **tidak ada di buku**. Gunakan hanya bila ditanya.

### Bukti rumus dan cara hitung

**Persamaan (1)** pada buku hlm 15: θ = arccos( (BA · BC) / (|BA| |BC|) ) x (180 / π). Kode: [joint_angles.py:84-97](../../src/features/joint_angles.py#L84-L97). Kode sama dengan Kode L2.1 [buku hlm 73](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=82).

**Contoh 1: sudut lutut kiri, frame 60 (titik lalu sudut).**

| Langkah | Hitungan | Hasil |
|---|---|---|
| Titik A (pinggul kiri) | x = 0,621440; y = 0,606766 | |
| Titik B (lutut kiri) | x = 0,627518; y = 0,714949 | |
| Titik C (pergelangan kiri) | x = 0,613172; y = 0,810936 | |
| BA = A - B | (0,621440 - 0,627518; 0,606766 - 0,714949) | (-0,006078; -0,108183) |
| BC = C - B | (0,613172 - 0,627518; 0,810936 - 0,714949) | (-0,014346; 0,095987) |
| BA . BC | (-0,006078)(-0,014346) + (-0,108183)(0,095987) = 0,0000872 - 0,0103842 | -0,010297 |
| panjang BA | akar(0,006078^2 + 0,108183^2) = akar(0,011740) | 0,108354 |
| panjang BC | akar(0,014346^2 + 0,095987^2) = akar(0,009419) | 0,097053 |
| cosinus | -0,010297 / (0,108354 x 0,097053) = -0,010297 / 0,010516 | -0,979166 |
| sudut | arccos(-0,979166) = 180 - arccos(0,979166) = 180 - 11,716 | **168,284 derajat** |

Hasil program: 168,283926. Cocok.

**Contoh 2: lutut kiri frame 107 (posisi bawah).** Titik: pinggul (0,579052; 0,686750), lutut (0,702085; 0,748195), pergelangan (0,615450; 0,803238). BA = (-0,123033; -0,061445), BC = (-0,086635; 0,055043). Hasil kali titik = 0,007277. Panjang BA = 0,137523 dan BC = 0,102641. Cosinus = 0,007277 / 0,014115 = 0,515516. Sudut = arccos(0,515516) = **58,968 derajat** (program: 58,968068).

**Contoh 3: sudut leher frame 60 (dua tiga-titik lalu rata-rata).**

| Sisi | Titik A (bahu) | Titik B (hidung) | Titik C (pinggul) | Sudut |
|---|---|---|---|---|
| Kiri | (0,647606; 0,409794) | (0,647792; 0,379596) | (0,621440; 0,606766) | BA = (-0,000185; 0,030198), BC = (-0,026352; 0,227170); cosinus 0,994027; **6,265492** |
| Kanan | (0,460437; 0,403425) | (0,647792; 0,379596) | (0,503805; 0,609536) | BA = (-0,187355; 0,023829), BC = (-0,143986; 0,229940); cosinus 0,633417; **50,697324** |

Leher = (6,265492 + 50,697324) / 2 = **28,481408**. Bila satu sisi tidak terbaca cukup sisi lain yang dipakai.

**Contoh 4: aturan visibility.** Sudut pergelangan kaki kiri memakai lutut kiri, pergelangan kiri, dan tumit kiri. Visibility minimum ketiganya dipakai. Pada `squat_backbend_p1_front` frame 0 nilainya (0,974; 0,966; 0,514). Karena 0,514 lebih kecil dari 0,6 sudut itu dibuat NaN. Sepuluh sudut lainnya tetap dihitung.

### Tanya-jawab A3

| # Pertanyaan | Jawaban lisan | Bukti kode | Bukti buku |
|---|---|---|---|
| **A3.1** Kenapa sudut jadi fitur utama dan koordinat pendukung? | Sudut menggambarkan hubungan antar bagian tubuh. Karena itu sudut dipilih sebagai fitur utama dan koordinat sebagai pendukung. Pada model akhir porsi kepentingan koordinat memang besar dan itu kami catat jujur. | [joint_angles.py:20-38](../../src/features/joint_angles.py#L20-L38) | “sedangkan joint coordinate menjadi fitur pendukung dalam proses klasifikasi postur” ([buku hlm 14](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=23)) |
| **A3.2** Apa rumus sudutnya? | Sudut di titik tengah dihitung dari dua vektor. Rumusnya arccos dari hasil kali titik dibagi panjang kedua vektor lalu diubah ke derajat. | [joint_angles.py:84-97](../../src/features/joint_angles.py#L84-L97) | Persamaan (1) [buku hlm 15](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=24); Kode L2.1 [buku hlm 73](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=82) |
| **A3.3** Sebelas sudut itu apa saja? | Sepuluh sudut sendi kiri dan kanan yaitu siku dan bahu dan pinggul dan lutut dan pergelangan kaki. Ditambah satu sudut leher. | [joint_angles.py:20-38](../../src/features/joint_angles.py#L20-L38) | 2.2.2.1 [buku hlm 16](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=25); Tabel L1.1 [buku hlm 72](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=81) |
| **A3.4** Bagaimana sudut leher dihitung? | Sudut leher adalah rata-rata dua sudut yaitu bahu-hidung-pinggul di sisi kiri dan di sisi kanan. Bila satu sisi tidak terbaca cukup sisi lain yang dipakai. | [joint_angles.py:33-36](../../src/features/joint_angles.py#L33-L36); [joint_angles.py:130-141](../../src/features/joint_angles.py#L130-L141) | Tabel L1.1 “Rata-rata aritmatika dari sudut sisi kiri dan kanan” ([buku hlm 72](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=81)) |
| **A3.5** Kenapa visibility minimal 0,6? | Titik hanya dipakai bila cukup terlihat. Angka 0,6 sama dengan yang dipakai Ko et al. Alasan angka itu sendiri tidak dibahas di buku. | [joint_angles.py:17](../../src/features/joint_angles.py#L17); [joint_angles.py:122-123](../../src/features/joint_angles.py#L122-L123) | 3.3.3.1 “nilai visibility minimal 0,6” ([buku hlm 33](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=42)); Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45); alasan angka **tidak ada di buku**; Ko et al. halaman 195837 |
| **A3.6** Kenapa hanya x dan y dan tanpa z? | Koordinat z dari satu kamera lebih berisik dibanding x dan y. Karena itu sudut dihitung dari x dan y saja. | [joint_angles.py:108-110](../../src/features/joint_angles.py#L108-L110); [joint_angles.py:117](../../src/features/joint_angles.py#L117) | “koordinat z (kedalaman) pada estimasi pose menggunakan kamera tunggal memiliki lebih banyak gangguan frekuensi tinggi” ([buku hlm 14](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=23)) (Arrowsmith) |
| **A3.7** Apa yang terjadi bila satu titik tidak terlihat? | Sudut yang memakai titik itu menjadi kosong tetapi sudut lain tetap dihitung. Frame hanya tidak dipakai bila semua sudutnya kosong. | [joint_angles.py:121-128](../../src/features/joint_angles.py#L121-L128); [joint_angles.py:145-150](../../src/features/joint_angles.py#L145-L150) | 3.2.4 “Frame yang tidak memiliki data landmark lengkap tidak digunakan” ([buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39)) |
| **A3.8** Koordinat MediaPipe kan ternormalisasi, apakah sudutnya terdistorsi? | Ya. x dan y dibagi lebar dan tinggi gambar sehingga skalanya beda di kedua sumbu. Sudut dari angka itu tidak sama dengan sudut anatomi di piksel. Namun pelatihan dan aplikasi memakai cara hitung dan bentuk potongan yang sama sehingga fiturnya konsisten. Dampak konversi ke piksel belum kami uji dan itu bisa jadi saran pengembangan. | [extract_landmarks.py:88-94](../../client_pipeline/scripts/extract_landmarks.py#L88-L94); [yolo_detector.py:55-66](../../src/detection/yolo_detector.py#L55-L66) | **tidak ada di buku**; Hamilton [buku hlm 14](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=23) hanya mendukung bahwa sudut MediaPipe bermakna; Ko halaman 195836 juga memakai koordinat ternormalisasi |
| **A3.9** Apa itu joint coordinate? | Joint coordinate adalah posisi titik tubuh yaitu x dan y dan z serta visibility. Koordinat ini dirata-ratakan per window di tahap berikutnya. | [sliding_window.py:26-29](../../src/features/sliding_window.py#L26-L29); [sliding_window.py:107-116](../../src/features/sliding_window.py#L107-L116) | 2.2.2.1 [buku hlm 14](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=23); 3.3.3.1 [buku hlm 34](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=43) |
| **A3.10** Apakah sudut dihitung per frame atau per window? | Sudut dihitung per frame. Window kemudian menyusun sudut dari 15 frame berurutan. | [sliding_window.py:14-30](../../src/features/sliding_window.py#L14-L30) | 3.3.3.1 [buku hlm 34](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=43) |
| **A3.11** Berapa persen sudut yang kosong? | Persentasenya tidak kami hitung secara terpisah. Kualitas data dinilai saat validasi dan saat pelabelan. Bila terlihat banyak data yang putus video itu kami ulang. | [label_phase.py:364-365](../../src/extraction/label_phase.py#L364-L365); [skeleton_draw.py:34-38](../../src/features/skeleton_draw.py#L34-L38) | 2.1.3 [buku hlm 10](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=19); 3.2.1 [buku hlm 28](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=37); 3.2.4 [buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39); kalimat "video itu kami ulang" adalah pernyataan Anda sendiri (pastikan benar) |
| **A3.12** Apa itu usable dan kenapa ada? | Frame usable punya minimal satu sudut terisi. Hanya frame usable yang bukan excluded yang membentuk run. | [joint_angles.py:145-150](../../src/features/joint_angles.py#L145-L150); [sliding_window.py:36](../../src/features/sliding_window.py#L36) | 3.2.4 [buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39) |
| **A3.13** Apakah kode sudut sama dengan Lampiran 2 buku? | Ya. Fungsi `calculate_angle` di kode sama baris demi baris dengan Kode L2.1 di Lampiran 2. | [joint_angles.py:84-97](../../src/features/joint_angles.py#L84-L97) | Kode L2.1 [buku hlm 73](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=82) |
| **A3.14** Apa gunanya `np.clip` pada cosinus? | Pembulatan komputer bisa membuat cosinus sedikit melewati satu atau minus satu. Pemotongan itu menjaga arccos tetap valid. | [joint_angles.py:95-96](../../src/features/joint_angles.py#L95-L96) | Kode L2.1 [buku hlm 73](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=82) |
| **A3.15** Sudut utama dihitung bagaimana? | Sudut utama squat adalah lutut dan bench adalah siku dan deadlift adalah pinggul. Nilainya rata-rata kiri dan kanan atau sisi yang terlihat saja. | [joint_angles.py:153-175](../../src/features/joint_angles.py#L153-L175) | 3.3.3.3 [buku hlm 39](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=48) |
| **A3.16** Apakah sudut dinormalisasi per orang? | Tidak. Sudut dinormalisasi Min-Max dengan angka dari data latih di A5. Per orang belum kami coba dan itu bisa jadi saran pengembangan. | lihat A5 | lihat A5 |

### Peta cakupan A3

| Elemen kode atau parameter | Pertanyaan |
|---|---|
| `calculate_angle` (rumus, vektor, arccos, clip, nol) | A3.2, A3.13, A3.14 |
| Daftar tiga titik dan 11 sudut | A3.3 |
| Sudut leher | A3.4 |
| Visibility 0,6 dan NaN | A3.5, A3.7, A3.11 |
| 2D tanpa z | A3.6 |
| Normalisasi koordinat dan distorsi | A3.8 |
| Joint coordinate | A3.1, A3.9 |
| Per frame atau per window | A3.10 |
| Usable | A3.12 |
| Sudut utama | A3.15 |
| Normalisasi per orang | A3.16 |

### Catatan istilah A3

| Istilah | Arti |
|---|---|
| Vektor | Panah dari satu titik ke titik lain. Di sini dari titik tengah sudut ke dua titik lainnya. |
| Hasil kali titik (dot product) | Angka dari dua vektor yang menunjukkan seberapa searah keduanya. |
| arccos | Kebalikan dari cosinus. Mengubah angka cosinus kembali menjadi sudut. |
| Radian dan derajat | Dua satuan sudut. 180 derajat sama dengan pi radian. |
| Visibility | Keyakinan bahwa titik terlihat. Nilai 0 sampai 1. |
| NaN | Nilai kosong. |
| Usable | Frame yang punya minimal satu sudut. |
| 2D | Hanya memakai x dan y. |
| Ternormalisasi (koordinat) | Posisi dibagi ukuran gambar sehingga bernilai 0 sampai 1. Bukan sama dengan normalisasi Min-Max di A5. |
| Sudut utama | Sudut yang mewakili gerakan satu latihan, dipakai untuk label dan hitung repetisi. |


## A4 Run dan pembagian training atau testing

**Kotak Gambar 3.2:** 6 Pengelompokan Data Berdasarkan Run, 7 Pembagian Data Training dan Testing. **Buku:** 3.2.5 [buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39) dan Tabel 3.2 [buku hlm 31](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=40), 2.1.5 [buku hlm 11](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=20), 3.3.3.1 [buku hlm 33](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=42), Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45), hasil 4.1 [buku hlm 48](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=57), keterbatasan [buku hlm 65](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=74). **Kode utama:** [sliding_window.py:33-52](../../src/features/sliding_window.py#L33-L52), [build_dataset.py:62-94](../../src/features/build_dataset.py#L62-L94), [build_dataset.py:97-110](../../src/features/build_dataset.py#L97-L110).

### Pertanyaan pembuka

**Dosen:** "Bagaimana data dibagi menjadi training dan testing, dan bagaimana mencegah kebocoran?"

> **Lisan:** Frame berurutan yang kelas dan fasenya sama dikelompokkan menjadi satu run. Setiap run masuk seluruhnya ke training atau ke testing sehingga satu bagian gerakan tidak terbelah ke dua sisi. Pembagian dilakukan per kelas dengan target 70 banding 30. Window baru dibentuk sesudah pembagian sehingga tidak ada window yang masuk ke kedua kelompok.

### Alur (tahap offline)

1. Untuk tiap video, hitung sudut tiap frame ([A3](#a3-joint-angle-11-sudut-dan-joint-coordinate)) lalu cari **run** ([build_dataset.py:54-59](../../src/features/build_dataset.py#L54-L59)).
2. Run = frame berurutan yang **bukan excluded**, **usable**, dan **kelasnya sama**. Run putus bila ada frame yang tidak memenuhi syarat atau kelas berganti ([sliding_window.py:33-52](../../src/features/sliding_window.py#L33-L52)).
3. Run sekelas yang hanya terpisah jeda **lima frame atau kurang** digabung menjadi satu **unit alokasi** ([build_dataset.py:97-110](../../src/features/build_dataset.py#L97-L110)).
4. Semua unit dari **seluruh video** dikumpulkan **per kelas** ([build_dataset.py:179-192](../../src/features/build_dataset.py#L179-L192)).
5. Untuk tiap kelas, unit dibagi ke training atau testing: unit terbesar dulu, ke sisi yang kekurangannya paling besar. Target testing 30 persen ([build_dataset.py:62-94](../../src/features/build_dataset.py#L62-L94), [build_dataset.py:197-211](../../src/features/build_dataset.py#L197-L211)).
6. Semua run dalam satu unit masuk ke sisi yang sama ([build_dataset.py:209-211](../../src/features/build_dataset.py#L209-L211)).
7. Sesudah itu baru normalisasi ([A5](#a5-normalisasi-min-max-pada-sudut)), window ([A6](#a6-sliding-window-dan-fitur-per-window)), dan flip ([A7](#a7-koordinat-relatif-dan-flip-horizontal)).

### Masuk dan keluar

| | Isi | Contoh nyata |
|---|---|---|
| **Masuk** | Tabel frame per video: 11 sudut, `phase`, `class`, penanda usable | `squat_correct_p1_left45_take01`: frame 0 sampai 38 dan 456 sampai 466 excluded |
| **Keluar** | Untuk tiap video: daftar run milik training dan daftar run milik testing | 9 run: **6 ke training** (31, 43, 48, 50, 44, 52 frame = 268) dan **3 ke testing** (51, 48, 50 frame = 149) |

Rincian 9 run contoh: 39 sampai 69 konsentrik (31 frame, training), 70 sampai 112 eksentrik (43, training), 113 sampai 160 konsentrik (48, training), 161 sampai 211 eksentrik (51, **testing**), 212 sampai 259 konsentrik (48, **testing**), 260 sampai 309 eksentrik (50, training), 310 sampai 353 konsentrik (44, training), 354 sampai 403 eksentrik (50, **testing**), 404 sampai 455 konsentrik (52, training).

### Kode inti 1: membentuk run

**Tujuan:** memotong satu video menjadi potongan-potongan berurutan yang sama kelasnya dan layak dipakai. Setiap potongan adalah satu **run**. Window kelak tidak boleh melewati batas run.

**Kode:** [sliding_window.py:33-52](../../src/features/sliding_window.py#L33-L52)

```python
def find_valid_runs(df, feat_df):
    """Pecah video jadi run: frame berurutan dengan kelas sama, bukan 'excluded', dan punya sudut."""
    # frame dipakai bila bukan 'excluded' dan punya sudut
    ok = (df["phase"] != "excluded").to_numpy() & feat_df["usable"].to_numpy()
    classes = df["class"].to_numpy()

    runs = []
    run_start = None
    # run putus saat kelas berganti atau frame tidak dipakai
    for i in range(len(df)):
        if ok[i] and (run_start is None or classes[i] == classes[run_start]):
            if run_start is None:
                run_start = i
        else:
            if run_start is not None and i - run_start > 0:
                runs.append((run_start, i))
            run_start = i if ok[i] else None
    if run_start is not None:
        runs.append((run_start, len(df)))
    return runs
```

**Urutan baca:** (1) `ok` benar untuk frame yang bukan excluded dan usable. (2) Loop `for i` memeriksa frame satu per satu. Bila frame ok dan (belum ada run berjalan atau kelasnya sama dengan kelas awal run), run berlanjut atau dimulai di `i`. (3) Bila tidak (frame tidak ok atau kelas berganti), run yang berjalan **ditutup** sebagai `(run_start, i)` dengan `i` tidak termasuk. Lalu `run_start = i if ok[i] else None`: bila frame `i` ok, run baru mulai di sini karena kelas berganti. (4) Setelah loop, run yang masih berjalan ditutup sampai akhir video.

### Kode inti 2: menggabung potongan yang hanya terpisah jeda pendek

**Tujuan:** satu fase gerakan kadang terpotong oleh satu dua frame yang titiknya hilang. Potongan-potongan itu digabung menjadi satu **unit** supaya satu gerakan tidak terbelah ke training dan testing.

**Kode:** [build_dataset.py:97-110](../../src/features/build_dataset.py#L97-L110)

```python
def group_fragmented_runs(df, runs, max_gap_frames):
    """Gabung run sekelas yang hanya terpisah jeda pendek, supaya satu gerakan tidak terbelah ke train dan test."""
    if not runs:
        return []
    groups = [[runs[0]]]
    for run in runs[1:]:
        prev_run = groups[-1][-1]
        gap = run[0] - prev_run[1]
        same_class = df["class"].iloc[run[0]] == df["class"].iloc[prev_run[0]]
        if same_class and 0 <= gap <= max_gap_frames:
            groups[-1].append(run)
        else:
            groups.append([run])
    return groups
```

**Urutan baca:** (1) `groups` dimulai dengan run pertama. (2) Untuk tiap run berikutnya, `gap` = awal run ini dikurangi akhir run sebelumnya. (3) `same_class`: kelas run ini sama dengan kelas run sebelumnya. (4) Bila `same_class` dan `gap` antara 0 dan 5 frame, run ditambahkan ke grup yang sama. Kalau tidak, ia memulai grup baru. (5) Hasilnya daftar grup. **Satu grup = satu unit alokasi.**

### Kode inti 3: membagi unit ke training atau testing

**Tujuan:** membagi unit milik satu kelas ke dua sisi sehingga jumlah frame testing mendekati 30 persen, tanpa memotong satu unit pun.

**Kode:** [build_dataset.py:62-94](../../src/features/build_dataset.py#L62-L94)

```python
def allocate_runs_balanced(items, test_fraction, rng):
    """Bagi run utuh ke train atau test mendekati target: run terbesar dulu, ke sisi yang paling kurang."""
    total = sum(length for _, length in items)
    if total == 0:
        return {}
    target_test = total * test_fraction
    target_train = total - target_test

    order = list(items)
    rng.shuffle(order)  # acak untuk memecah seri
    order.sort(key=lambda kv: kv[1], reverse=True)

    assignment = {}
    test_sum = 0.0
    train_sum = 0.0
    for key, length in order:
        test_deficit = target_test - test_sum
        train_deficit = target_train - train_sum
        if test_deficit >= train_deficit:
            assignment[key] = "test"
            test_sum += length
        else:
            assignment[key] = "train"
            train_sum += length

    # bila satu sisi kosong, pindahkan run terkecil agar kedua sisi terwakili
    sides = set(assignment.values())
    if len(items) >= 2 and len(sides) == 1:
        smallest_key = min(order, key=lambda kv: kv[1])[0]
        only_side = sides.pop()
        assignment[smallest_key] = "test" if only_side == "train" else "train"

    return assignment
```

**Urutan baca:** (1) `total` = jumlah panjang semua unit kelas ini. `target_test` = total kali 0,3 dan `target_train` = sisanya. (2) `rng.shuffle(order)` mengacak urutan **hanya untuk memecah seri**. Lalu `sort(..., reverse=True)` mengurutkan dari unit **terbesar**. Unit yang panjangnya sama tetap berurutan seperti hasil acakan. (3) Untuk tiap unit: `test_deficit` = target testing dikurangi yang sudah terisi, `train_deficit` sama untuk training. Bila `test_deficit >= train_deficit` unit masuk testing, kalau tidak masuk training. (4) Bagian akhir: bila ternyata semua unit jatuh ke satu sisi, unit terkecil dipindah ke sisi lain agar kedua sisi terwakili.

### Kode inti 4: putaran per kelas dan pengaman

**Tujuan:** menjalankan pembagian tadi untuk setiap kelas lalu memasukkan setiap unit ke daftar training atau testing video asalnya.

**Kode:** [build_dataset.py:199-211](../../src/features/build_dataset.py#L199-L211)

```python
    for cls, items in sorted(pool_by_class.items()):
        assignment = allocate_runs_balanced(items, args.test_size, rng)
        n_train = sum(1 for v in assignment.values() if v == "train")
        n_test = sum(1 for v in assignment.values() if v == "test")
        frames_train = sum(length for (key, length) in items if assignment.get(key) == "train")
        frames_test = sum(length for (key, length) in items if assignment.get(key) == "test")
        total_frames = frames_train + frames_test
        pct = frames_test / total_frames * 100 if total_frames else 0
        print(f"  {cls}: {n_train} run train + {n_test} run test "
              f"({frames_train} + {frames_test} frame, test={pct:.1f}%)")
        for (vi, group), length in items:
            target = per_video_train_runs[vi] if assignment[(vi, group)] == "train" else per_video_test_runs[vi]
            target.extend(group)  # satu grup selalu ke sisi yang sama
```

**Urutan baca:** (1) `for cls, items in sorted(pool_by_class.items())` mengulang tiap kelas dengan daftar unitnya. (2) `assignment = allocate_runs_balanced(...)` hasilnya kamus: unit mana ke sisi mana. (3) Baris `print` hanya melaporkan jumlah run dan frame per sisi. (4) `for (vi, group), length in items:` memasangkan tiap unit dengan video asalnya `vi` lalu `target.extend(group)` memasukkan **seluruh run dalam grup** ke daftar sisi yang sama.

Pengaman setelah itu: semua kelas training harus ada di testing ([build_dataset.py:293-297](../../src/features/build_dataset.py#L293-L297)), dan semua video harus punya panjang window yang sama ([build_dataset.py:257-264](../../src/features/build_dataset.py#L257-L264)).

### Peta main() pada `build_dataset.py` (sutradara)

| Langkah | Isi | Baris | Bagian |
|---|---|---|---|
| 1 | sudut per frame dan run semua video | [build_dataset.py:179-192](../../src/features/build_dataset.py#L179-L192) | A3, A4 |
| 2 | alokasi run ke training atau testing per kelas | [build_dataset.py:194-211](../../src/features/build_dataset.py#L194-L211) | A4 |
| 3 | normalisasi Min-Max (min dan max dari frame training) | [build_dataset.py:213-226](../../src/features/build_dataset.py#L213-L226) | A5 |
| 4 | bangun window dari run milik tiap sisi | [build_dataset.py:228-251](../../src/features/build_dataset.py#L228-L251) | A6 |
| 5 | flip horizontal untuk training | [build_dataset.py:282-288](../../src/features/build_dataset.py#L282-L288) | A7 |
| simpan | tabel train dan test, scaler, konfigurasi fitur | [build_dataset.py:299-350](../../src/features/build_dataset.py#L299-L350) | A5, A6 |

### Tabel parameter

| Parameter | Nilai di buku | Letak di buku | Baris kode | Bawaan perintah |
|---|---|---|---|---|
| Target testing | 30 persen (70:30) | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45); 2.1.5 [buku hlm 11](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=20) | [build_dataset.py:145](../../src/features/build_dataset.py#L145) | 0,3 |
| Seed acak | 42 | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) | [build_dataset.py:146](../../src/features/build_dataset.py#L146), [build_dataset.py:176-177](../../src/features/build_dataset.py#L176-L177) | 42 |
| Satuan pembagian | run | 3.2.5 [buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39) | [build_dataset.py:199-211](../../src/features/build_dataset.py#L199-L211) | - |
| Jeda penggabungan | **tidak ada di buku** | - | [build_dataset.py:142-144](../../src/features/build_dataset.py#L142-L144) | 5 frame |
| Pembagian per kelas lintas video | **tidak ada di buku** (buku menyebut "per jenis latihan" dan "berdasarkan run") | 3.2.5 [buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39) | [build_dataset.py:181-192](../../src/features/build_dataset.py#L181-L192) | - |
| Syarat run | bukan excluded, usable, kelas sama | 3.2.4 [buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39) | [sliding_window.py:36](../../src/features/sliding_window.py#L36) | - |
| Batas run minimal | 15 frame (satu window) | hlm 52 [buku hlm 52](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=61) | [sliding_window.py:94-95](../../src/features/sliding_window.py#L94-L95) | - |

### Angka nyata

| Angka | Nilai | Sumber |
|---|---|---|
| Tabel 3.2 (window) | bench 7.176 = 5.308 + 1.868; squat 8.842 = 6.365 + 2.477; deadlift 11.063 = 7.976 + 3.087; **total 27.081 = 19.649 + 7.432** | resmi, buku [buku hlm 31](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=40) |
| Proporsi testing | total 27,4 persen; squat 28,0; bench 26,0; deadlift 27,9 | turunan angka resmi |
| Run lalu unit | squat 427 run menjadi 307 unit (9 video bergabung); bench 314 menjadi 312 (1 video); deadlift 328 menjadi 291 (8 video) | hitungan tambahan |
| Frame training dan testing | squat 10.172 + 4.348 (testing 29,9 persen); bench 8.579 + 3.696 (30,1); deadlift 11.753 + 5.000 (29,8); **total 30.504 + 13.044 frame (testing 30,0 persen)** | hitungan tambahan |
| Panjang rata-rata unit (training berbanding testing) | squat 51,4 berbanding 39,9 frame; bench 43,1 berbanding 32,7; deadlift 61,2 berbanding 50,5 | hitungan tambahan |
| Frame menjadi window | squat: 10.172 frame training menjadi 6.365 window (63 persen); 4.348 frame testing menjadi 2.477 window (57 persen) | hitungan tambahan |
| Run kurang dari 15 frame (tidak bisa jadi window) | squat 142 (119 di antaranya potongan kecil yang diapit frame kosong), bench 10, deadlift 33; total 185 run (619 frame) | hitungan tambahan |
| Jejak kelas `squat_correct_concentric` | 53 unit, 2.735 frame, target testing 820,5. Langkah 1 sampai 16 masuk training. Langkah 17 (panjang 61) **pertama masuk testing**. Hasil: 1.916 training + 819 testing (29,9 persen) | hitungan tambahan |
| Proporsi testing per kelas | 18,8 persen (squat backbend eccentric: 163 dari 868) sampai 32,0 persen (squat backbend concentric: 517 dari 1.617) | turunan angka resmi (Tabel 3.1 dan 4.2) |
| Contoh gabungan | `squat_backbend_p1_front`: enam run kecil (0-17, 18-21, 23-24, 26-32, 34-35, 36-37) dengan jeda 1, 2, 2, 2, 1 frame digabung menjadi **satu unit 29 frame**, fase eksentrik. Dari unit ini akhirnya **0 window**: 3 window dibuang karena `left_ankle_angle` kosong pada frame 0 sampai 10 (penggabungan hanya menentukan sisi training atau testing dan tidak membentuk window) | hitungan tambahan |

### Cara hitung dan bukti

**1. Run (deret mainan).** Misal 10 frame: frame 0 excluded; frame 1 sampai 3 konsentrik; frame 4 konsentrik tetapi tidak usable; frame 5 dan 6 konsentrik; frame 7 sampai 9 eksentrik.

| Frame | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| Kelas | excl | C | C | C | C | C | C | E | E | E |
| ok (bukan excluded dan usable) | tidak | ya | ya | ya | **tidak** | ya | ya | ya | ya | ya |

Hasil: frame 0 dibuang. Run A = (1, 4) yaitu frame 1 sampai 3. Frame 4 tidak ok sehingga memutus run. Run B = (5, 7) yaitu frame 5 dan 6. Di frame 7 kelas berganti maka run C = (7, 10) yaitu frame 7 sampai 9.

**2. Penggabungan.** Run A dan B sama-sama konsentrik. Jeda = awal B dikurangi akhir A = 5 - 4 = **1 frame**. Karena jeda 1 tidak lebih dari 5, A dan B menjadi satu unit (3 + 2 = 5 frame). Run C kelasnya beda sehingga unit sendiri.

**3. Pembagian defisit (deret mainan).** Satu kelas punya 5 unit dengan panjang 60, 50, 40, 30, 20 (total 200). Target testing = 200 x 0,3 = 60 dan target training = 140.

| Urutan | Panjang | Kurang testing | Kurang training | Keputusan | Terisi testing | Terisi training |
|---|---|---|---|---|---|---|
| 1 | 60 | 60 | 140 | training (60 kurang dari 140) | 0 | 60 |
| 2 | 50 | 60 | 80 | training | 0 | 110 |
| 3 | 40 | 60 | 30 | **testing** (60 tidak kurang dari 30) | 40 | 110 |
| 4 | 30 | 20 | 30 | training (20 kurang dari 30) | 40 | 140 |
| 5 | 20 | 20 | 0 | **testing** | 60 | 140 |

Hasil: training 140 (60 + 50 + 30) dan testing 60 (40 + 20) = tepat 70:30.

**4. Pembagian nyata `squat_correct_concentric`.** Total 2.735 frame, target testing 820,5 dan target training 1.914,5. Langkah 1 panjang 98: kurang testing 820,5 dan kurang training 1.914,5 sehingga training. Demikian sampai langkah 16. Pada langkah 17 (panjang 61) kurang training tinggal 796,5 sedangkan kurang testing 820,5. Karena 820,5 tidak kurang dari 796,5 unit itu masuk **testing**. Sesudahnya masuk bergantian.

**5. Mengapa testing 27,4 persen dan bukan 30 persen.** Target 30 persen dihitung dari **frame** run (hasilnya 30,0 persen). Angka yang dilaporkan dihitung dari **window**. Satu run yang panjangnya L frame menghasilkan L - 14 window (14 frame awal belum membentuk window penuh), dan run kurang dari 15 frame tidak menghasilkan window sama sekali. Unit testing rata-rata lebih pendek dari unit training (karena unit terbesar dialokasikan lebih dulu ke training). Maka testing kehilangan persentase lebih besar: squat 4.348 frame menjadi 2.477 window (57 persen), sedangkan 10.172 frame training menjadi 6.365 window (63 persen).

### Tanya-jawab A4

| # Pertanyaan | Jawaban lisan | Bukti kode | Bukti buku |
|---|---|---|---|
| **A4.1** Apa itu run? | Run adalah rangkaian frame berurutan yang kelas postur dan fase geraknya sama. Dalam satu repetisi ada satu run konsentrik dan satu run eksentrik. | [sliding_window.py:33-52](../../src/features/sliding_window.py#L33-L52) | 3.2.5 “yaitu rangkaian frame berurutan yang memiliki kelas postur dan fase gerakan yang sama” ([buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39)) |
| **A4.2** Kenapa dibagi per run dan tidak per window atau per frame? | Window berurutan berbagi 14 dari 15 frame. Kalau window dibagi acak maka potongan gerakan yang sama muncul di training dan testing. Karena itu satu run dimasukkan utuh ke satu sisi. | [build_dataset.py:209-211](../../src/features/build_dataset.py#L209-L211) | 3.2.5 “Setiap run ditempatkan seluruhnya pada data training atau testing agar bagian gerakan yang sama tidak terbagi ke kedua kelompok” ([buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39)); hlm 52 [buku hlm 52](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=61) |
| **A4.3** Kapan window dibentuk? | Window dibentuk sesudah pembagian. Jadi tidak ada window yang masuk ke kedua kelompok. | [build_dataset.py:228-251](../../src/features/build_dataset.py#L228-L251) | “kemudian window dibentuk setelah pembagian sehingga tidak ada window yang masuk ke kedua kelompok” ([buku hlm 48](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=57)) |
| **A4.4** Bagaimana algoritma pembagiannya? | Unit dari satu kelas diurutkan dari yang terbesar. Tiap unit masuk ke sisi yang kekurangannya paling besar terhadap target 70 banding 30. | [build_dataset.py:62-94](../../src/features/build_dataset.py#L62-L94) | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) (hanya targetnya); algoritma **tidak ada di buku** |
| **A4.5** Apa gunanya seed 42 bila algoritmanya pasti? | Seed hanya memecah seri pada unit yang panjangnya sama. Dengan seed yang sama hasil pembagian selalu sama. | [build_dataset.py:70-72](../../src/features/build_dataset.py#L70-L72); [build_dataset.py:176-177](../../src/features/build_dataset.py#L176-L177) | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45); “menggunakan seed 42” ([buku hlm 48](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=57)) |
| **A4.6** Kenapa pembagian per kelas dan lintas video? | Targetnya setiap kelas terwakili di kedua sisi dengan perbandingan mendekati 70 banding 30. Maka unit tiap kelas dikumpulkan dari semua video lalu dibagi. | [build_dataset.py:181-192](../../src/features/build_dataset.py#L181-L192); [build_dataset.py:199-211](../../src/features/build_dataset.py#L199-L211) | **tidak ada di buku** (buku hanya menyebut berdasarkan run dengan target 70:30) |
| **A4.7** Kenapa testing 27,4 persen dan bukan 30 persen? | Target 30 persen dihitung dari frame run dan hasilnya 30,0 persen. Window dihitung sesudahnya dan tiap run kehilangan 14 frame awal. Unit testing lebih pendek sehingga porsinya menjadi 27,4 persen. | [sliding_window.py:94-97](../../src/features/sliding_window.py#L94-L97) | Tabel 3.2 [buku hlm 31](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=40) (27.081 = 19.649 + 7.432); hlm 52 “Empat belas frame pertama pada setiap run belum membentuk window lengkap” ([buku hlm 52](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=61)); 27,4 persen **tidak ditulis di buku** |
| **A4.8** Apakah data testing independen dari training? | Tidak sepenuhnya. Peserta dan rekaman yang sama ada di training dan testing meski potongan geraknya berbeda. Karena itu ada pengujian pada orang baru. | [build_dataset.py:199-211](../../src/features/build_dataset.py#L199-L211) | “Pada pembagian 70:30, partisipan yang sama terdapat pada data training dan data testing” ([buku hlm 65](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=74)); [buku hlm 49](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=58) |
| **A4.9** Apakah semua kombinasi peserta dan sudut terwakili di training? | Pembagian per kelas lintas video tidak menjamin setiap rekaman terwakili di kedua sisi. Hal itu sudah kami periksa di data dan polanya sesuai penjelasan ini. Namun tidak kami jadikan pengujian resmi. | [build_dataset.py:199-211](../../src/features/build_dataset.py#L199-L211) | **tidak ada di buku** (keputusan: tidak masuk buku; jawab dengan teori) |
| **A4.10** Kenapa tidak dibagi per video saja? | Pembagian per video membuat setiap rekaman muncul di kedua sisi sehingga lebih mudah dan hasilnya cenderung lebih tinggi. Pembagian kami lebih ketat. Per video tidak dipakai sebagai angka resmi. | [build_dataset.py:62-94](../../src/features/build_dataset.py#L62-L94) | **tidak ada di buku** |
| **A4.11** Kenapa berbeda dari proposal yang menyebut pembagian berimbang per kelas? | Di proposal pembagian dibayangkan pada sampel temporal. Kami membaliknya: run dibagi dulu lalu window dibentuk. Tujuannya mencegah kebocoran karena window berbagi 14 dari 15 frame. Itu lebih ketat dari rencana awal. | [build_dataset.py:194-211](../../src/features/build_dataset.py#L194-L211); [build_dataset.py:228-251](../../src/features/build_dataset.py#L228-L251) | 3.2.5 [buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39); proposal 8.2 (berkas `docs\C14230133_Timothy Jonathan David Teguh - proposal.pdf`) |
| **A4.12** Apa itu unit atau grup dan kenapa run digabung bila jeda 5 frame atau kurang? | Satu fase gerak kadang terpotong satu dua frame yang titiknya hilang. Potongan itu digabung supaya tidak terbelah ke training dan testing. | [build_dataset.py:97-110](../../src/features/build_dataset.py#L97-L110); [build_dataset.py:142-144](../../src/features/build_dataset.py#L142-L144) | **tidak ada di buku** |
| **A4.13** Kenapa run kurang dari 15 frame tidak dipakai? | Satu window butuh 15 frame berurutan. Run yang lebih pendek tidak bisa membentuk window. Run itu tetap ikut menentukan sisi pembagian. | [sliding_window.py:94-95](../../src/features/sliding_window.py#L94-L95) | hlm 52 “Run yang lebih pendek dari 15 frame” ([buku hlm 52](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=61)) |
| **A4.14** Kenapa frame excluded atau tanpa sudut memutus run? | Window tidak boleh melewati bagian yang dibuang. Karena itu run putus di sana. | [sliding_window.py:36](../../src/features/sliding_window.py#L36); [sliding_window.py:42-49](../../src/features/sliding_window.py#L42-L49) | 3.2.4 [buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39) |
| **A4.15** Bagaimana bila satu sisi kosong? | Unit terkecil dipindah ke sisi yang kosong supaya kedua sisi terwakili. | [build_dataset.py:87-92](../../src/features/build_dataset.py#L87-L92) | **tidak ada di buku** |
| **A4.16** Bagaimana dipastikan semua kelas ada di testing? | Setelah pembagian kode memeriksa setiap kelas training punya sampel di testing dan memberi pesan bila tidak. | [build_dataset.py:293-297](../../src/features/build_dataset.py#L293-L297) | **tidak ada di buku** |
| **A4.17** Apa yang terjadi bila fps video berbeda? | Panjang window bisa berbeda antar video dan datanya tidak bisa digabung. Program berhenti dengan pesan galat. | [build_dataset.py:257-264](../../src/features/build_dataset.py#L257-L264) | **tidak ada di buku** |
| **A4.18** Apakah sudut kamera dan peserta ikut menentukan pembagian? | Tidak. Pembagian hanya per kelas. Kolom sudut kamera dan peserta tetap disimpan di tiap sampel untuk analisis sesudahnya. | [sliding_window.py:87](../../src/features/sliding_window.py#L87); [sliding_window.py:126-141](../../src/features/sliding_window.py#L126-L141) | 3.2.2 [buku hlm 28](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=37) |

### Peta cakupan A4

| Elemen kode atau parameter | Pertanyaan |
|---|---|
| `find_valid_runs` (syarat run, putus) | A4.1, A4.14 |
| `group_fragmented_runs` (jeda 5) | A4.12 |
| `allocate_runs_balanced` (defisit, seri, sisi kosong) | A4.4, A4.5, A4.15 |
| Putaran per kelas (`pool_by_class`) | A4.6, A4.9, A4.10 |
| Pengaman (semua kelas ada, fps sama) | A4.16, A4.17 |
| Seed 42 | A4.5 |
| 70 banding 30 dan 27,4 persen | A4.4, A4.7 |
| Bocor atau tidak | A4.2, A4.3, A4.8 |
| Beda dari proposal | A4.11 |
| Run pendek | A4.13 |
| Sudut kamera dan peserta | A4.18 |

### Catatan istilah A4

| Istilah | Arti |
|---|---|
| Run | Rangkaian frame berurutan dengan kelas yang sama dan semua frame layak pakai. |
| Unit alokasi (atau grup) | Satu run, atau beberapa run sekelas yang hanya terpisah jeda lima frame atau kurang. Satu unit selalu masuk ke satu sisi. |
| Sisi | Training atau testing. "Sisi yang sama" berarti sama-sama training atau sama-sama testing. |
| Defisit (kekurangan) | Selisih antara target jumlah frame sebuah sisi dan jumlah yang sudah masuk. Unit baru dimasukkan ke sisi yang defisitnya lebih besar. |
| Kebocoran (data leakage) | Potongan data yang hampir sama muncul di training dan testing sehingga hasil uji terlihat lebih baik dari kenyataan. |
| Seri | Dua unit dengan panjang sama. Urutannya ditentukan oleh acakan dengan seed 42. |
| Seed | Angka awal pengacakan. Seed yang sama menghasilkan urutan acak yang sama. |
| Stride | Pergeseran antar window (satu frame). Dibahas di A6. |
| Target (70:30) | Perbandingan yang dituju. Hasil akhirnya mendekati dan tidak persis. |


## A5 Normalisasi Min-Max pada sudut

**Kotak Gambar 3.2:** 8 Normalisasi Min-Max pada Joint Angle. **Buku:** Persamaan (5) [buku hlm 18](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=27) dan alasan 2.2.2.4 [buku hlm 18](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=27), Ruang Lingkup butir 3d [buku hlm 3](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=12), 3.3.3.1 [buku hlm 33](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=42), scaler dipakai kembali [buku hlm 32](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=41), 2.1.4 [buku hlm 11](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=20). Tabel 3.4 **tidak** punya baris normalisasi. **Kode utama:** [window_scaler.py:12-51](../../src/features/window_scaler.py#L12-L51), [build_dataset.py:213-226](../../src/features/build_dataset.py#L213-L226).

### Pertanyaan pembuka

**Dosen:** "Bagaimana proses normalisasinya, dan dari data mana nilai minimum dan maksimumnya?"

> **Lisan:** Setiap sudut dinormalisasi dengan rumus nilai dikurangi minimum dibagi selisih maksimum dan minimum. Minimum dan maksimum dicari dari frame data latih saja. Rumus yang sama lalu dipakai pada semua data yaitu latih dan uji dan aplikasi. Nilai minimum dan maksimum itu disimpan di dalam model.

### Alur (tahap offline)

1. Dari langkah A4 sudah diketahui run mana yang masuk training.
2. Kumpulkan **frame** dari semua run training, hanya 11 kolom sudutnya ([build_dataset.py:214-220](../../src/features/build_dataset.py#L214-L220)).
3. `fit_frame`: catat sudut terkecil dan terbesar tiap kolom, mengabaikan NaN ([window_scaler.py:19-27](../../src/features/window_scaler.py#L19-L27)).
4. `transform_frame`: ubah **semua frame semua video** (training dan testing) ke skala 0 sampai 1 dengan Persamaan 5 ([window_scaler.py:29-39](../../src/features/window_scaler.py#L29-L39), dipanggil di [build_dataset.py:222-223](../../src/features/build_dataset.py#L222-L223)).
5. Window dibentuk dari frame yang **sudah** dinormalisasi ([A6](#a6-sliding-window-dan-fitur-per-window)). Koordinat tidak disentuh.
6. Daftar kolom sudut pada window dicatat di scaler ([window_scaler.py:42-51](../../src/features/window_scaler.py#L42-L51)), lalu scaler disimpan ([build_dataset.py:314-318](../../src/features/build_dataset.py#L314-L318)).
7. Saat melatih, scaler dan Random Forest digabung menjadi **satu berkas model** ([train_model.py:123-138](../../src/training/train_model.py#L123-L138)). Tahap live memakai berkas itu (dibahas di berkas live yang terpisah).

### Masuk dan keluar

| | Isi | Contoh nyata (squat) |
|---|---|---|
| **Masuk** | Sudut dalam derajat per frame | lutut kiri frame 60 = 168,283926 derajat; frame 107 = 58,968068 |
| **Parameter** | min dan max tiap sudut dari frame training | lutut kiri: min 39,220008, max 179,997864 (dari 10.172 frame training squat) |
| **Keluar** | Sudut berskala sekitar 0 sampai 1 | 168,283926 menjadi **0,916791**; 58,968068 menjadi **0,140278** |

### Kode inti 1: mencatat min dan max (hanya dari data latih)

**Tujuan:** menyimpan sudut terkecil dan terbesar setiap kolom dari **frame data latih saja**, supaya data uji tidak ikut menentukan skala.

**Kode:** [window_scaler.py:19-27](../../src/features/window_scaler.py#L19-L27)

```python
    def fit_frame(self, frame_df, columns=ANGLE_COLUMNS):
        """Catat sudut terkecil dan terbesar dari frame latih saja."""
        for col in columns:
            if col not in frame_df.columns:
                continue
            values = frame_df[col].to_numpy(dtype=float)
            self.angle_min_[col] = float(np.nanmin(values))
            self.angle_max_[col] = float(np.nanmax(values))
        return self
```

**Urutan baca:** (1) `for col in columns` mengulang 11 kolom sudut. (2) `values = frame_df[col].to_numpy(dtype=float)` mengambil nilai kolom itu. (3) `np.nanmin` dan `np.nanmax` mencari nilai terkecil dan terbesar sambil **melewati NaN**. (4) Hasilnya disimpan di kamus `angle_min_` dan `angle_max_` dengan nama sudut sebagai kunci.

### Kode inti 2: memakai rumus Persamaan 5 pada tiap frame

**Tujuan:** mengubah sudut tiap frame ke skala nol sampai satu memakai min dan max yang sudah dicatat. Dipakai untuk data latih **dan** uji sebelum window dibentuk.

**Kode:** [window_scaler.py:29-39](../../src/features/window_scaler.py#L29-L39)

```python
    def transform_frame(self, frame_df, columns=ANGLE_COLUMNS):
        """Ubah sudut tiap frame ke skala 0 sampai 1 (Persamaan 5), untuk data latih dan uji sebelum window dibentuk."""
        frame_df = frame_df.copy()
        for col in columns:
            if col not in self.angle_min_ or col not in frame_df.columns:
                continue
            lo, hi = self.angle_min_[col], self.angle_max_[col]
            span = hi - lo
            # Persamaan 5: (nilai - min) / (max - min)
            frame_df[col] = 0.0 if span == 0 else (frame_df[col] - lo) / span
        return frame_df
```

**Urutan baca:** (1) `frame_df.copy()` menyalin supaya data asli tidak berubah. (2) `lo, hi` adalah min dan max kolom itu dan `span = hi - lo` selisihnya. (3) `0.0 if span == 0 else (frame_df[col] - lo) / span`: bila selisih nol hasilnya 0,0 untuk menghindari pembagian nol, kalau tidak dipakai Persamaan 5. (4) Tidak ada pemotongan: nilai di luar min dan max menghasilkan angka di bawah 0 atau di atas 1.

### Kode inti 3: pilihan Anda, `transform` untuk per window (dipakai di tahap live)

**Tujuan:** memakai rumus yang **sama** pada satu window yang sudah berisi 363 fitur, yaitu di aplikasi live dan di dalam model. Karena rumusnya bekerja per angka, hasilnya sama dengan menormalisasi frame dulu lalu menyusun window. Detail penggunaan di tahap live dibahas di berkas live yang terpisah.

**Kode:** [window_scaler.py:54-66](../../src/features/window_scaler.py#L54-L66)

```python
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

**Urutan baca:** (1) `X` dibuat salinan tabel. (2) `for base, cols in self.angle_cols_by_base_.items()`: untuk setiap sudut, `cols` adalah ke-15 kolom `_f0` sampai `_f14` miliknya. (3) `X[cols] = ... (X[cols] - lo) / span`: seluruh 15 kolom diubah sekaligus dengan min dan max sudut itu. (4) Kolom koordinat tidak ada di `angle_cols_by_base_` sehingga tidak berubah.

### Tabel parameter

| Parameter | Nilai di buku | Letak di buku | Baris kode |
|---|---|---|---|
| Metode | Min-Max, rentang 0 sampai 1 | 2.2.2.4 [buku hlm 18](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=27) | [window_scaler.py:37-38](../../src/features/window_scaler.py#L37-L38) |
| Kolom yang dinormalisasi | 11 kolom joint angle saja | 3.3.3.1 [buku hlm 33](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=42); 2.2.2.4 [buku hlm 18](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=27) | [window_scaler.py:7](../../src/features/window_scaler.py#L7) |
| Asal min dan max | data training | Persamaan 5 [buku hlm 18](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=27) | [build_dataset.py:214-221](../../src/features/build_dataset.py#L214-L221) |
| Dipakai untuk testing dan aplikasi | ya, min dan max yang sama | “data training yang sama juga digunakan untuk normalisasi data testing dan implementasi aplikasi” ([buku hlm 19](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=28)) (kalimat bermula di hlm 18: "Nilai minimum dan maksimum dari") | [build_dataset.py:222-223](../../src/features/build_dataset.py#L222-L223) |
| Pemotongan nilai (clip) | **tidak ada di buku** | - | tidak ada pemotongan di [window_scaler.py:29-39](../../src/features/window_scaler.py#L29-L39) |
| Selisih nol | **tidak ada di buku** | - | [window_scaler.py:37-38](../../src/features/window_scaler.py#L37-L38) (hasil 0,0) |
| Koordinat | tidak dinormalisasi | 3.3.3.1 [buku hlm 33](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=42) | [window_scaler.py:1](../../src/features/window_scaler.py#L1) |
| Penyimpanan | scaler ikut model | “Scaler pada setiap model digunakan kembali saat aplikasi dijalankan agar normalisasi mengikuti parameter training” ([buku hlm 32](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=41)) | [train_model.py:123-138](../../src/training/train_model.py#L123-L138) |

### Angka nyata

Rentang min dan max dari frame training (hitungan tambahan, dari scaler di dalam `*_rf.pkl`):

| Sudut | Squat | Bench press | Deadlift |
|---|---|---|---|
| lutut kiri | 39,22 sampai 180,00 | 41,54 sampai 180,00 | 38,21 sampai 180,00 |
| siku kiri | 0,37 sampai 180,00 | 24,59 sampai 179,88 | 24,06 sampai 180,00 |
| pinggul kiri | 7,79 sampai 180,00 | 51,70 sampai 171,92 | 0,47 sampai 179,99 |
| leher | 1,50 sampai 112,67 | **25,39 sampai 59,57** (sempit) | 0,16 sampai 110,96 |
| pergelangan kaki kanan | 36,20 sampai 179,99 | 0,46 sampai 179,96 | 36,12 sampai 179,99 |

| Angka | Nilai | Sumber |
|---|---|---|
| Frame training untuk mencari min dan max | squat 10.172; bench 8.579; deadlift 11.753 | hitungan tambahan |
| Nilai uji di luar rentang 0 sampai 1 | squat 52 dari 408.705 (0,013 persen); bench 107 dari 308.220 (0,035 persen); deadlift 100 dari 509.355 (0,020 persen) | hitungan tambahan |
| Nilai uji terkecil | -0,220 (`right_ankle_angle_f3` pada `squat_kneeinward_p1_front` test_w67: sudut 4,58 derajat lebih kecil dari min training 36,20) | hitungan tambahan |
| Contoh window uji | `squat_backbend_p1_right45_take01` test_w0 (frame 81 sampai 95): lutut kiri frame 81 = 145,37 derajat menjadi 0,7540; frame 95 = 170,68 menjadi 0,9338 | hitungan tambahan |
| Uji latih lawan live | 777 window latih dibandingkan dengan jalur live: selisih fitur 0 | hitungan tambahan (16 sampai 17 Nov) |

### Bukti rumus dan cara hitung

**Persamaan (5)** buku hlm 18: θ′ = (θ - θ_min) / (θ_max - θ_min). Kode: [window_scaler.py:37-38](../../src/features/window_scaler.py#L37-L38) (`(nilai - lo) / span`). Cocok baris demi baris.

**Contoh 1: lutut kiri squat.** min = 39,220008 dan max = 179,997864 sehingga selisih = 140,777856.

| Sudut asli | Pengurangan | Pembagian | Hasil |
|---|---|---|---|
| 168,283926 (frame 60, berdiri) | 168,283926 - 39,220008 = 129,063918 | 129,063918 / 140,777856 | **0,916791** |
| 58,968068 (frame 107, posisi bawah) | 58,968068 - 39,220008 = 19,748060 | 19,748060 / 140,777856 | **0,140278** |
| 145,37 (window uji frame 81) | 145,37 - 39,220008 = 106,149992 | 106,149992 / 140,777856 | **0,754025** |

Nilai tersimpan di data cocok dengan hitungan tangan (0,9168; 0,1403; 0,7540).

**Contoh 2: nilai di luar nol sampai satu.** Pergelangan kaki kanan squat: min = 36,197487, max = 179,991058, selisih 143,793571. Sudut uji 4,58 derajat: (4,58 - 36,197487) / 143,793571 = -31,617487 / 143,793571 = **-0,2199** (dibulatkan -0,220). Karena rumus tidak memotong, nilainya negatif.

**Contoh 3: sudut yang sempit.** Leher bench press min 25,39 dan max 59,57, selisih 34,18. Perubahan 10 derajat berarti 10 / 34,18 = **0,29**. Pada sudut lain berselisih 120 sampai 180 derajat, perubahan 10 derajat hanya sekitar 0,06 sampai 0,08. Jadi sudut yang rentangnya sempit lebih peka.

**Contoh 4: beda orang dengan min dan max yang sama (lutut kiri squat benar, kamera left45, nilai tengah window; persentil 5, median, 95).** Peserta 1: 0,125; 0,464; 0,933 (57; 105; 171 derajat). Peserta 2: 0,070; 0,452; 0,933 (49; 103; 171). Peserta 3: 0,310; 0,485; 0,983 (83; 108; 178). Min dan max yang dipakai sama (39,22 dan 180,00). Angka ini hitungan tambahan.

### Penjelasan A5.14 (bila didesak): "min dan max dari tiga orang, bukankah harus dihitung per orang saat live?"

- **Yang benar:** rentang orang baru bisa berbeda sehingga nilainya bisa keluar dari 0 sampai 1. Ini keterbatasan. Buku menyebut tiga peserta dan hasil orang baru jauh lebih rendah ([buku hlm 65](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=74)).
- **Batasnya:** sudut dari arccos berada di 0 sampai 180 derajat. Maksimum latih kebanyakan sudah hampir 180 sehingga "maksimum 250" tidak mungkin. Masalahnya ada di sisi **minimum** dan pada sudut yang rentangnya sempit.
- **Kenapa tidak per orang saat live (penjelasan kita, bukan dari buku):** (1) di awal sesi rentang gerak penuh orang itu belum diketahui. (2) Model harus dilatih dengan cara yang sama. (3) Per orang bisa **menghapus kesalahan postur**: jongkok dangkal akan terlihat "paling dalam" bagi dirinya sendiri. (4) Mencari min dan max dari data uji sendiri saat evaluasi adalah kebocoran data.
- **Yang dilakukan buku:** ukuran badan untuk **koordinat** dikurangi lewat koordinat relatif (hlm 19, Lee et al.). Untuk **sudut** tidak ada normalisasi per orang.
- **Kalimat penutup:** "Itu saran yang baik untuk pengembangan lanjutan. Kami belum mencobanya. Pilihan sekarang mengikuti parameter training seperti pada buku hlm 19 dan hlm 32." Rujukan keterbatasan: hlm 65 dan Saran 1 di hlm 68.

### Tanya-jawab A5

| # Pertanyaan | Jawaban lisan | Bukti kode | Bukti buku |
|---|---|---|---|
| **A5.1** Bagaimana proses normalisasinya? | Min dan max tiap sudut dicari dari frame data latih. Lalu semua sudut dihitung dengan nilai dikurangi min dibagi selisih max dan min. Hasilnya berskala sekitar nol sampai satu. | [window_scaler.py:19-39](../../src/features/window_scaler.py#L19-L39) | Persamaan (5) [buku hlm 18](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=27) |
| **A5.2** Kenapa memakai Min-Max? | Rentang tiap sudut berbeda-beda. Normalisasi menyamakan skala supaya sendi yang rentangnya besar tidak mendominasi. Ko et al. juga memakai Min-Max. | [window_scaler.py:37-38](../../src/features/window_scaler.py#L37-L38) | “menyamakan skala setiap fitur dan mengurangi pengaruh perbedaan rentang nilai” ([buku hlm 18](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=27)); Ruang Lingkup butir 3d [buku hlm 3](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=12) |
| **A5.3** Kenapa hanya pada sudut dan bukan pada koordinat? | Buku menetapkan normalisasi hanya pada data joint angle. Koordinat dari MediaPipe sudah berskala nol sampai satu. | [window_scaler.py:1](../../src/features/window_scaler.py#L1); [window_scaler.py:58-59](../../src/features/window_scaler.py#L58-L59) | 3.3.3.1 “hanya pada data joint angle” ([buku hlm 33](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=42)); alasan koordinat sudah nol sampai satu adalah penjelasan kami |
| **A5.4** Dari data mana min dan max dihitung? | Hanya dari frame data latih. Frame data uji tidak ikut. | [build_dataset.py:214-221](../../src/features/build_dataset.py#L214-L221) | Persamaan (5) [buku hlm 18](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=27) |
| **A5.5** Apakah data uji tidak diubah kalau min dan max dari data latih? | Data uji tetap diubah dengan rumus yang sama. Hanya min dan max yang dihitung dari data latih. Jadi data uji tidak memengaruhi skalanya. | [build_dataset.py:222-223](../../src/features/build_dataset.py#L222-L223) | “juga digunakan untuk normalisasi data testing dan implementasi aplikasi” ([buku hlm 19](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=28)) |
| **A5.6** Kenapa normalisasi dilakukan per frame sebelum window? | Rumusnya bekerja per angka sehingga hasilnya sama dengan menormalisasi window sesudahnya. Cara per frame lebih sederhana saat melatih. | [build_dataset.py:222-223](../../src/features/build_dataset.py#L222-L223); [window_scaler.py:54-66](../../src/features/window_scaler.py#L54-L66) | **tidak ada di buku**; 2.1.4 [buku hlm 11](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=20) |
| **A5.7** Apakah nilainya dipotong di 0 dan 1? | Tidak. Nilai di luar min dan max menghasilkan angka di bawah nol atau di atas satu. Pada data uji hanya sekitar 0,01 sampai 0,04 persen nilai yang begitu. | [window_scaler.py:37-38](../../src/features/window_scaler.py#L37-L38) | **tidak ada di buku** |
| **A5.8** Bagaimana bila min sama dengan max? | Hasilnya dibuat 0,0 supaya tidak terjadi pembagian dengan nol. | [window_scaler.py:37-38](../../src/features/window_scaler.py#L37-L38) | **tidak ada di buku** |
| **A5.9** Kenapa scaler disimpan di dalam model? | Supaya aplikasi memakai min dan max yang sama dengan pelatihan. Scaler dan Random Forest digabung menjadi satu berkas. | [train_model.py:123-138](../../src/training/train_model.py#L123-L138) | “Scaler pada setiap model digunakan kembali saat aplikasi dijalankan agar normalisasi mengikuti parameter training” ([buku hlm 32](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=41)) |
| **A5.10** Bukankah Random Forest tidak peka skala? | Benar. Pohon keputusan pada dasarnya tidak peka skala. Normalisasi dipakai mengikuti Ko et al. dan alasan di buku. Dampaknya pada Random Forest tidak kami uji dan kami tidak mengklaim ia menaikkan akurasi. | [window_scaler.py:1](../../src/features/window_scaler.py#L1) | 2.2.2.4 [buku hlm 18](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=27); efek pada RF **tidak ada di buku** |
| **A5.11** Berapa nilai min dan max contohnya? | Pada squat lutut kiri min 39,22 derajat dan max 180,00 derajat. Nilai lengkap tiap sudut disimpan di dalam berkas model. | [window_scaler.py:14-16](../../src/features/window_scaler.py#L14-L16) | hitungan tambahan |
| **A5.12** Kenapa ada nilai negatif? | Sudut di data uji kadang lebih kecil dari min latih. Contoh 4,58 derajat dibanding min 36,20 menghasilkan minus 0,22. Rumus tidak memotong nilai. | [window_scaler.py:37-38](../../src/features/window_scaler.py#L37-L38) | **tidak ada di buku** |
| **A5.13** Apa yang dinormalisasi per orang atau ukuran tubuh? | Untuk sudut tidak ada normalisasi per orang. Pengaruh ukuran badan pada koordinat dikurangi lewat koordinat relatif di A7. | lihat A7 | 2.2.2.5 [buku hlm 19](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=28) |
| **A5.14** Min dan max dari tiga orang. Bukankah harus per orang saat live? | Kekhawatiran itu benar sebagian. Rentang orang baru bisa berbeda sehingga nilai bisa keluar dari nol sampai satu. Min dan max kami bekukan dari data latih supaya mengikuti parameter training. Normalisasi per orang saat live belum kami coba dan itu bisa jadi saran pengembangan. | [window_scaler.py:54-66](../../src/features/window_scaler.py#L54-L66) (live tidak menghitung ulang min max) | [buku hlm 65](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=74); Saran [buku hlm 68](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=77); penjelasan alasan di atas adalah penjelasan kami |
| **A5.15** Apakah kode normalisasi ada di Lampiran buku? | Tidak. Lampiran 2 hanya memuat joint angle dan sliding window dan cosine. Normalisasi dijelaskan dengan Persamaan 5. | - | Lampiran 2 [buku hlm 73](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=82) |

### Peta cakupan A5

| Elemen kode atau parameter | Pertanyaan |
|---|---|
| `fit_frame` (min dan max, NaN) | A5.1, A5.4 |
| `transform_frame` (rumus, span nol, tanpa clip) | A5.1, A5.5, A5.7, A5.8, A5.12 |
| `transform` (per window, live) | A5.6, A5.14 |
| `configure_columns` (daftar kolom) | A5.6 |
| Penyimpanan di model | A5.9 |
| Kolom yang dinormalisasi | A5.3 |
| Alasan Min-Max dan Random Forest | A5.2, A5.10 |
| Nilai min dan max contoh | A5.11 |
| Per orang atau live | A5.13, A5.14 |
| Lampiran | A5.15 |

### Catatan istilah A5

| Istilah | Arti |
|---|---|
| Normalisasi Min-Max | Mengubah angka ke skala 0 sampai 1 dengan rumus (nilai - min) / (max - min). |
| Min dan max | Nilai terkecil dan terbesar sebuah sudut pada data latih. |
| Skala | Besar rentang angka. Sudut berskala derajat (0 sampai 180) sedangkan hasil normalisasi 0 sampai 1. |
| Fit | Menghitung dan menyimpan parameter (di sini min dan max). |
| Transform | Memakai parameter itu untuk mengubah data. |
| Pipeline | Rangkaian langkah yang disimpan satu paket: scaler lalu Random Forest. |
| Clip | Memotong nilai agar tidak keluar dari rentang. Di sini tidak dipakai. |
| Normalisasi per orang | Menghitung min dan max khusus untuk satu orang. Tidak dilakukan. |
| Normalisasi koordinat MediaPipe | Bawaan MediaPipe: x dan y dibagi ukuran gambar. **Bukan** Min-Max di A5. |


## A6 Sliding window dan fitur per window

**Kotak Gambar 3.2:** 9 Sliding Window (15 frame, stride 1), 10 Fitur Joint Angle dan Koordinat Rata-rata. **Buku:** Persamaan (2) dan (3) [buku hlm 17](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=26), 3.3.3.1 [buku hlm 34](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=43), Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45), Tabel 4.6 [buku hlm 55](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=64), Kode L2.2 [buku hlm 73](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=82), 14 frame awal [buku hlm 52](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=61). **Kode utama:** [sliding_window.py:80-149](../../src/features/sliding_window.py#L80-L149).

### Pertanyaan pembuka

**Dosen:** "Bagaimana sliding window dibentuk dan apa isi satu sampel?"

> **Lisan:** Dalam satu run diambil 15 frame berurutan lalu digeser satu frame sampai run habis. Setiap window menjadi satu baris fitur. Isinya sebelas sudut dari 15 frame yaitu 165 fitur ditambah rata-rata koordinat 33 titik sebanyak 132 fitur dan 66 fitur koordinat relatif sehingga totalnya 363 fitur.

### Alur (tahap offline)

1. Panjang window: `swl = round(fps x 0,5)` yaitu 15 frame ([sliding_window.py:83-85](../../src/features/sliding_window.py#L83-L85)).
2. Untuk **setiap run** (A4) yang panjangnya minimal 15 frame, hitung jumlah window `swm = panjang run - 15 + 1` ([sliding_window.py:92-97](../../src/features/sliding_window.py#L92-L97)).
3. Geser awal window `w_start` dari awal run satu frame demi satu frame ([sliding_window.py:97-99](../../src/features/sliding_window.py#L97-L99)).
4. **165 fitur sudut**: 11 sudut x 15 frame, urut waktu, bernama `namaSudut_f0` sampai `namaSudut_f14` ([sliding_window.py:101-105](../../src/features/sliding_window.py#L101-L105)).
5. **132 fitur rata-rata koordinat**: untuk tiap dari 33 titik, rata-rata x, y, z, visibility dari 15 frame ([sliding_window.py:107-116](../../src/features/sliding_window.py#L107-L116)).
6. **66 fitur koordinat relatif** dihitung dari rata-rata itu ([A7](#a7-koordinat-relatif-dan-flip-horizontal); [sliding_window.py:117-119](../../src/features/sliding_window.py#L117-L119)).
7. Window yang masih memuat nilai kosong (NaN) **dibuang** ([sliding_window.py:121-124](../../src/features/sliding_window.py#L121-L124)).
8. Keterangan window dicatat: `window_id`, kelas dan fase dari frame awal, frame awal dan akhir, `window_len_frames`, fps ([sliding_window.py:126-141](../../src/features/sliding_window.py#L126-L141)).

### Masuk dan keluar

| | Isi | Contoh nyata |
|---|---|---|
| **Masuk** | Run training atau testing, sudut yang sudah dinormalisasi ([A5](#a5-normalisasi-min-max-pada-sudut)), koordinat mentah | run konsentrik frame 39 sampai 69 (31 frame) milik `squat_correct_p1_left45` |
| **Keluar** | Satu baris per window: 15 kolom keterangan + 363 fitur | 17 window dari run itu. Window pertama = frame 39 sampai 53, kelas `squat_correct_concentric` |

Seluruh `squat_correct_p1_left45`: **184 window training** (dari 6 run: 31, 43, 48, 50, 44, 52 frame menjadi 17, 29, 34, 36, 30, 38 window) dan **107 window testing** (dari 3 run: 51, 48, 50 frame menjadi 37, 34, 36 window), total 291 window.

### Kode inti 1: panjang window dan jumlah window (Persamaan 2 dan 3)

**Tujuan:** menentukan berapa frame satu window dan berapa banyak window yang bisa dibuat dari satu run. Ini bukti rumus buku sama dengan kode.

**Kode:** [sliding_window.py:83-99](../../src/features/sliding_window.py#L83-L99)

```python
    fps = float(df["fps"].iloc[0]) if "fps" in df.columns else 30.0
    # Persamaan 2: panjang window (frame)
    swl = max(1, round(fps * window_sec))

    meta_cols = ["exercise", "posture_class", "participant_id", "camera_angle", "take", "source_video"]
    windows = []
    window_idx = 0
    n_dropped_nan = 0
    # satu run pada satu waktu; window tidak melewati batas run
    for run_start, run_end in runs:
        run_len = run_end - run_start
        if run_len < swl:
            continue
        swm = run_len - swl + 1  # Persamaan 3: jumlah window dalam satu run
        for w_start in range(run_start, run_start + swm, stride):
            w_end = w_start + swl  # batas akhir, tidak termasuk
            window_feat = feat_df.iloc[w_start:w_end]
```

**Urutan baca:** (1) `fps` dibaca dari kolom `fps` CSV. (2) `swl = max(1, round(fps * window_sec))`: panjang window dalam frame, dibulatkan, minimal 1. Dengan `window_sec` 0,5 dan fps sekitar 30 hasilnya 15. (3) `for run_start, run_end in runs`: satu run pada satu waktu sehingga window **tidak melewati batas run**. (4) `if run_len < swl: continue`: run yang lebih pendek dari satu window dilewati. (5) `swm = run_len - swl + 1`: jumlah window (Persamaan 3). (6) `for w_start in range(run_start, run_start + swm, stride)`: awal window digeser sebanyak `stride` (satu frame) dari awal run. (7) `w_end = w_start + swl` batas akhir (tidak termasuk) dan `window_feat` adalah 15 baris frame itu.

### Kode inti 2: membentuk 165 + 132 fitur dan membuang window berNaN

**Tujuan:** mengubah 15 frame menjadi satu baris fitur: sudut diurutkan per frame, koordinat dirata-ratakan, lalu window yang tidak lengkap dibuang.

**Kode:** [sliding_window.py:101-124](../../src/features/sliding_window.py#L101-L124)

```python
            # 165 fitur: 11 sudut x 15 frame, urut waktu
            angle_block = {}
            for f in range(swl):
                for col in ANGLE_COLUMNS:
                    angle_block[f"{col}_f{f}"] = window_feat[col].iloc[f]

            # 132 fitur: rata-rata x, y, z, visibility dari 33 landmark
            coord_block = {}
            for name in POSE_LANDMARK_NAMES:
                for axis in ("x", "y", "z", "v"):
                    col = f"{name}_{axis}"
                    if coord_mode == "mean":
                        coord_block[f"coord_mean_{col}"] = window_feat[col].mean()
                    else:
                        for f in range(swl):
                            coord_block[f"coord_{col}_f{f}"] = window_feat[col].iloc[f]
            # 66 fitur: koordinat relatif (Persamaan 6-9)
            if coord_relative:
                coord_block.update(compute_relative_coordinates(coord_block))

            # window yang masih memuat nilai kosong (NaN) dibuang
            if any(v != v for v in angle_block.values()) or any(v != v for v in coord_block.values()):
                n_dropped_nan += 1
                continue
```

**Urutan baca:** (1) `for f in range(swl): for col in ANGLE_COLUMNS:` mengulang 15 frame lalu 11 sudut dan menyimpan nilainya ke `angle_block["namaSudut_f{f}"]`. Itu 15 x 11 = **165** fitur. (2) `for name in POSE_LANDMARK_NAMES: for axis in ("x","y","z","v")`: 33 titik x 4 nilai. (3) `coord_mode == "mean"` (bawaan produksi): `window_feat[col].mean()` rata-rata kolom itu pada 15 frame. Itu **132** fitur. (4) `if coord_relative:` menambah 66 fitur relatif (A7). (5) `any(v != v for v in ...)`: `v != v` hanya benar untuk NaN. Bila ada satu saja NaN pada sudut atau koordinat, window dibuang dan dihitung di `n_dropped_nan`.

### Tabel parameter

| Parameter | Nilai di buku | Letak di buku | Baris kode | Bawaan perintah |
|---|---|---|---|---|
| Durasi window | 0,5 detik | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) | [build_dataset.py:137-138](../../src/features/build_dataset.py#L137-L138) | **1,0** (produksi pakai `--window-sec 0.5`) |
| Jumlah frame | 15 | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) | [sliding_window.py:85](../../src/features/sliding_window.py#L85) (dihitung) | 15 bila durasi 0,5 |
| Stride | 1 frame | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45); 3.3.3.1 [buku hlm 34](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=43) | [build_dataset.py:139-140](../../src/features/build_dataset.py#L139-L140) | 1 |
| Fitur sudut | 165 | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) | [sliding_window.py:101-105](../../src/features/sliding_window.py#L101-L105) | - |
| Fitur rata-rata koordinat | 132 | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45); “setiap landmark memiliki satu nilai yang mewakili posisi selama satu window” ([buku hlm 34](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=43)) | [sliding_window.py:107-116](../../src/features/sliding_window.py#L107-L116); [build_dataset.py:150-152](../../src/features/build_dataset.py#L150-L152) | `mean` |
| Fitur relatif | 66 | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) | [sliding_window.py:117-119](../../src/features/sliding_window.py#L117-L119); [build_dataset.py:153-155](../../src/features/build_dataset.py#L153-L155) | **mati** (produksi pakai `--coord-relative`) |
| Total fitur | 363 | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) | [build_dataset.py:113-131](../../src/features/build_dataset.py#L113-L131) | - |
| Window dengan NaN | tidak digunakan | 3.2.4 [buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39) | [sliding_window.py:121-124](../../src/features/sliding_window.py#L121-L124) | - |
| Panjang window sama antar video | **tidak ada di buku** | - | [build_dataset.py:257-264](../../src/features/build_dataset.py#L257-L264) | - |

Ingat: tanpa flag pada perintah, `--window-sec` bernilai 1,0 dan relatif dan flip **mati**. Perintah produksi: `build_dataset.py <latihan> --window-sec 0.5 --coord-relative --flip-augment`.

### Angka nyata

| Angka | Nilai | Sumber |
|---|---|---|
| Panjang window | 15 frame. fps video 29,863 sampai 30,072 sehingga `round(fps x 0,5)` selalu 15 pada 81 video | hitungan tambahan |
| Tabel 3.2 | 27.081 window = 19.649 training + 7.432 testing | resmi, buku [buku hlm 31](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=40) |
| Hitungan rumus Persamaan 3 per run lalu dikurangi window berNaN | squat training 7.319 - 954 = **6.365**; squat testing 2.791 - 314 = **2.477**; bench training 5.805 - 497 = **5.308**; bench testing 2.127 - 259 = **1.868**; deadlift training 8.995 - 1.019 = **7.976**; deadlift testing 3.516 - 429 = **3.087**. Total 30.553 - 3.472 = **27.081** | hitungan tambahan; **cocok persis Tabel 3.2** |
| Run kurang dari 15 frame (dilewati) | 185 run (619 frame) | hitungan tambahan |
| Panjang window pada enam berkas pembagian | 15 pada semuanya | hitungan tambahan |
| Fitur | 165 + 132 + 66 = 363. Tabel akhir: 15 kolom keterangan + 363 fitur = 378 kolom | buku Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45); hitungan tambahan |
| Uji panjang window (F1 weighted pada pembagian 70:30) | 0,5 detik: squat 0,8818; bench 0,9148; deadlift 0,9545. Tertinggi: squat 0,8 detik (0,9186), bench 0,8 detik (0,9574), deadlift 1,0 detik (0,9783) | resmi, Tabel 4.6 [buku hlm 55](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=64) |

### Bukti rumus dan cara hitung

**Persamaan (2)** buku hlm 17: swl = fps x t. Kode [sliding_window.py:85](../../src/features/sliding_window.py#L85). **Beda jujur:** kode memakai pembulatan dan nilai minimal 1 sedangkan buku menulis tanpa pembulatan. Contoh: fps 30,006233 x 0,5 = 15,003 menjadi **15**; fps 29,863 x 0,5 = 14,93 menjadi 15; fps 30,072 x 0,5 = 15,04 menjadi 15.

**Persamaan (3)** buku hlm 17: swm = Frames - swl + 1. Kode [sliding_window.py:96](../../src/features/sliding_window.py#L96). **Beda jujur:** di buku "Frames" ditulis jumlah total frame dalam video, tetapi pada kode dan di Lampiran Kode L2.2 [buku hlm 73](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=82) yang dihitung adalah panjang **run**. Hasilnya cocok dengan Tabel 3.2 (lihat tabel di atas).

**Contoh 1: satu run (titik waktu).** Run 60 frame, swl = 15: swm = 60 - 15 + 1 = **46 window**. Window pertama frame 0 sampai 14, kedua frame 1 sampai 15, dan seterusnya sampai window ke-46 frame 45 sampai 59. Kolom "jumlah window yang terbentuk" selalu panjang run dikurangi 14. Angka 14 adalah 15 dikurangi 1: 14 frame pertama run belum bisa menjadi akhir window penuh. Window yang dibuang karena NaN dihitung terpisah.

**Contoh 2: run nyata.** Run 31 frame menjadi 31 - 14 = 17 window. Enam run training `squat_correct_p1_left45` (31, 43, 48, 50, 44, 52) menjadi 17, 29, 34, 36, 30, 38 = 184 window. Tiga run testing (51, 48, 50) menjadi 37, 34, 36 = 107 window.

**Contoh 3: 165 fitur sudut.** 11 sudut x 15 frame = 165. Nama kolomnya `left_knee_angle_f0` sampai `left_knee_angle_f14` dan seterusnya untuk tiap sudut. Pada window pertama `squat_correct_p1_left45` (frame 39 sampai 53): `left_knee_angle_f0` = **0,714887** (frame 39; sudut asli 139,860272 derajat), `left_knee_angle_f14` = **0,892751** (frame 53; asli 164,899541). Nilainya sudah ternormalisasi (A5) dan urut waktu.

**Contoh 4: rata-rata koordinat (titik).** `coord_mean_nose_x` adalah rata-rata `nose_x` pada 15 frame. Nilai frame 39 sampai 53: 0,659253; 0,656749; 0,655556; 0,655898; 0,655891; 0,654591; 0,652882; 0,651539; 0,651579; 0,651196; 0,650884; 0,650428; 0,649232; 0,649133; 0,649143. Jumlahnya 9,793954. Rata-rata = 9,793954 / 15 = **0,652930**, sama dengan nilai di data. Hal yang sama dilakukan untuk 132 kolom (33 titik x x, y, z, visibility).

**Contoh 5: pembuangan window.** Bila satu saja dari 165 sudut atau 132 koordinat kosong, seluruh window dibuang. Pada seluruh data 3.472 window dibuang dari 30.553 window rumus. Hasilnya tepat 27.081 seperti di Tabel 3.2.

### Tanya-jawab A6

| # Pertanyaan | Jawaban lisan | Bukti kode | Bukti buku |
|---|---|---|---|
| **A6.1** Apa itu sliding window dan kenapa dipakai? | Sliding window mengubah beberapa frame berurutan menjadi satu sampel. Dengan begitu model melihat urutan gerakan dan bukan hanya satu frame. | [sliding_window.py:80-149](../../src/features/sliding_window.py#L80-L149) | 2.2.2.2 [buku hlm 17](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=26); [buku hlm 16](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=25) |
| **A6.2** Bagaimana panjang window dihitung? | Panjang window adalah fps dikali durasi yaitu 30 kali 0,5 sehingga 15 frame. Kode membulatkan hasilnya. | [sliding_window.py:85](../../src/features/sliding_window.py#L85) | Persamaan (2) [buku hlm 17](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=26) |
| **A6.3** Apa arti stride 1? | Window digeser satu frame setiap kali. Jadi dua window berurutan berbagi 14 dari 15 frame. | [sliding_window.py:97](../../src/features/sliding_window.py#L97); [build_dataset.py:139-140](../../src/features/build_dataset.py#L139-L140) | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45); “Dua window berurutan” ([buku hlm 52](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=61)) |
| **A6.4** Berapa window dalam satu run? | Panjang run dikurangi 14. Misalnya run 60 frame menghasilkan 46 window. | [sliding_window.py:96](../../src/features/sliding_window.py#L96) | Persamaan (3) [buku hlm 17](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=26); Kode L2.2 [buku hlm 73](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=82) |
| **A6.5** Kenapa window tidak boleh melewati batas run? | Satu window harus berisi satu kelas dan satu fase saja. Karena itu window dibuat per run. | [sliding_window.py:92-99](../../src/features/sliding_window.py#L92-L99) | 3.2.5 [buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39) |
| **A6.6** Apa saja isi satu window (363 fitur)? | Isinya 165 sudut dan 132 rata-rata koordinat dan 66 koordinat relatif. Totalnya 363 fitur. | [build_dataset.py:113-131](../../src/features/build_dataset.py#L113-L131) | 3.3.3.1 “setiap sampel memiliki total 363 fitur” ([buku hlm 34](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=43)) |
| **A6.7** Kenapa koordinat dirata-ratakan dan tidak dipakai 15 frame penuh? | Supaya setiap landmark punya satu nilai yang mewakili posisinya selama satu window. Fitur juga lebih ringkas yaitu 132 dan bukan ribuan. | [sliding_window.py:107-116](../../src/features/sliding_window.py#L107-L116) | 3.3.3.1 “setiap landmark memiliki satu nilai yang mewakili posisi selama satu window” ([buku hlm 34](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=43)) |
| **A6.8** Apa arti nama kolom `left_knee_angle_f0`? | Itu sudut lutut kiri pada frame ke-0 di dalam window. Angka di belakang `_f` adalah urutan frame 0 sampai 14. | {{L src/features/sliding_window.py 101 105 ::: angle_block[f"{col}_f{f}"]}} | **tidak ada di buku** (nama kolom) |
| **A6.9** Apa yang terjadi bila ada nilai kosong di window? | Window itu dibuang. Satu nilai kosong saja sudah cukup untuk membuang seluruh window. | [sliding_window.py:121-124](../../src/features/sliding_window.py#L121-L124) | 3.2.4 “Frame yang tidak memiliki data landmark lengkap tidak digunakan dalam pembentukan sampel temporal” ([buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39)); hlm 52 “window dengan fitur sudut tidak valid juga tidak menghasilkan prediksi” ([buku hlm 52](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=61)) |
| **A6.10** Kenapa 0,5 detik atau 15 frame? | Buku menyebutnya kompromi antara kecepatan respons dan jumlah sampel. Window yang lebih panjang memberi F1 lebih tinggi pada pembagian 70:30 tetapi jumlah sampelnya turun. | [sliding_window.py:85](../../src/features/sliding_window.py#L85) | Tabel 4.6 “window 0,5 detik atau 15 frame dipertahankan sebagai kompromi antara kecepatan respons dan jumlah sampel” ([buku hlm 55](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=64)) |
| **A6.11** Kenapa window yang lebih panjang tidak dipakai padahal F1-nya lebih tinggi? | Seluruh pengujian sistem real-time memakai 15 frame. Window yang lebih panjang hanya diuji pada pembagian 70:30. Window lebih panjang juga menunda respons dan mengurangi jumlah sampel. | [build_dataset.py:137-138](../../src/features/build_dataset.py#L137-L138) | “Seluruh pengujian sistem real-time menggunakan 15 frame” ([buku hlm 55](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=64)) |
| **A6.12** Apa kelas dan fase sebuah window? | Diambil dari frame awal window. Karena satu run punya kelas yang sama maka seluruh frame window itu sama kelasnya. | [sliding_window.py:126-128](../../src/features/sliding_window.py#L126-L128) | 3.2.5 [buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39) |
| **A6.13** Berapa total window dan bagaimana angkanya dibuktikan? | Totalnya 27.081 window. Jumlah dari rumus per run dikurangi window berNaN menghasilkan 27.081 persis seperti Tabel 3.2. | [sliding_window.py:96](../../src/features/sliding_window.py#L96); [sliding_window.py:121-124](../../src/features/sliding_window.py#L121-L124) | Tabel 3.2 [buku hlm 31](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=40); hitungan tambahan |
| **A6.14** Apakah kode sama dengan Lampiran Kode L2.2? | Ya. Baris yang membentuk `swl` dan `swm` dan blok sudut sama dengan Kode L2.2 di Lampiran 2. | [sliding_window.py:83-105](../../src/features/sliding_window.py#L83-L105) | Kode L2.2 [buku hlm 73](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=82) |
| **A6.15** Kenapa buku menulis Frames video tetapi kode memakai panjang run? | Window tidak boleh melewati batas run sehingga yang dihitung adalah panjang run. Hasil jumlahnya cocok dengan Tabel 3.2. | [sliding_window.py:93-96](../../src/features/sliding_window.py#L93-L96) | Persamaan (3) [buku hlm 17](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=26); 3.2.5 [buku hlm 30](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=39) |
| **A6.16** Apakah window dari video berbeda fps bisa digabung? | Tidak. Bila panjang window berbeda program berhenti dengan pesan galat. Semua video latih menghasilkan 15 frame. | [build_dataset.py:257-264](../../src/features/build_dataset.py#L257-L264) | **tidak ada di buku** |
| **A6.17** Apa bedanya `--coord-mode mean` dan `flatten`? | `mean` adalah yang dipakai produksi. `flatten` hanya eksperimen pembanding yang menyimpan koordinat tiap frame. | [sliding_window.py:112-116](../../src/features/sliding_window.py#L112-L116); [build_dataset.py:150-152](../../src/features/build_dataset.py#L150-L152) | **tidak ada di buku** |
| **A6.18** Berapa window pada satu video contoh? | Pada `squat_correct_p1_left45` ada 184 window training dan 107 window testing yaitu 291 window. | [sliding_window.py:92-99](../../src/features/sliding_window.py#L92-L99) | hitungan tambahan |

### Peta cakupan A6

| Elemen kode atau parameter | Pertanyaan |
|---|---|
| `swl` (Persamaan 2) | A6.2, A6.10, A6.11, A6.14 |
| `swm` (Persamaan 3) dan run | A6.4, A6.5, A6.13, A6.15 |
| Stride | A6.3 |
| 165 fitur sudut dan penamaan | A6.6, A6.8 |
| 132 rata-rata koordinat, mean atau flatten | A6.7, A6.17 |
| 66 relatif | A6.6 (detail di A7) |
| Pembuangan NaN | A6.9, A6.13 |
| Metadata window | A6.12 |
| Panjang window sama antar video | A6.16 |
| Bukti terhadap Tabel 3.2 dan Lampiran | A6.13, A6.14 |
| Contoh satu video | A6.18 |

### Catatan istilah A6

| Istilah | Arti |
|---|---|
| Sliding window | Jendela yang bergeser sepanjang run untuk mengambil potongan frame berurutan. |
| Window | Satu potongan 15 frame yang menjadi satu sampel. |
| swl | Panjang window dalam frame (sliding window length). |
| swm | Jumlah window yang terbentuk dari satu run. |
| Stride | Besar geseran window. Di sini satu frame. |
| Fitur | Satu angka masukan model. |
| `_f0` sampai `_f14` | Nomor frame di dalam window. |
| Rata-rata koordinat | Rata-rata nilai x atau y atau z atau visibility sebuah titik pada 15 frame. |
| Flatten | Menaruh semua nilai tiap frame sebagai kolom sendiri. Hanya pembanding. |
| NaN | Nilai kosong. Window yang memuatnya dibuang. |
| Temporal | Berhubungan dengan urutan waktu. |


## A7 Koordinat relatif dan flip horizontal

Ini dua metode pengolahan data yang paling menentukan pada pengujian orang baru (Tabel 4.5): **A7a koordinat relatif** (kotak 11) dan **A7b flip horizontal** (kotak 12).

**Kotak Gambar 3.2:** 11 Relative Coordinate, 12 Data Training? lalu Horizontal Flipping atau Tanpa Augmentasi. **Buku:** relatif 2.2.2.5 [buku hlm 19](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=28) dan Persamaan (6) sampai (9) [buku hlm 19](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=28), dirangkum per window [buku hlm 20](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=29); flip 2.2.2.6 [buku hlm 20](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=29) dan Persamaan (10) [buku hlm 20](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=29); 3.3.3.1 [buku hlm 34](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=43); Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45); Tabel 4.5 [buku hlm 54](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=63). **Kode utama:** [joint_angles.py:59-74](../../src/features/joint_angles.py#L59-L74), [augmentation.py:12-40](../../src/features/augmentation.py#L12-L40).

### Pertanyaan pembuka

**Dosen:** "Apa itu koordinat relatif dan flip horizontal, dan kenapa dipakai?"

> **Lisan:** Koordinat relatif memindahkan pusat koordinat ke tengah pinggul lalu membagi dengan panjang torso. Dengan begitu posisi dan ukuran tubuh di gambar lebih kecil pengaruhnya. Flip horizontal mencerminkan data latih kiri ke kanan untuk menambah variasi. Model akhir yang memakai keduanya memberi F1 weighted LOPO lebih tinggi daripada model dasar pada ketiga latihan.

> **Catatan:** kalimat terakhir mengacu pada Tabel 4.5 hlm 54: F1 weighted LOPO naik dari varian A ke D pada ketiga latihan (naik 0,02 sampai 0,06). Varian D juga memakai batas minimum sampel daun 4 sehingga kenaikan tidak hanya dari dua metode ini. Jangan berkata "lebih akurat" tanpa menyebut LOPO.

### Alur (tahap offline)

**A7a Relatif**

1. Sesudah window terbentuk, ambil rata-rata x dan y titik pinggul kiri dan kanan lalu hitung titik tengah pinggul ([joint_angles.py:61-63](../../src/features/joint_angles.py#L61-L63)).
2. Hitung titik tengah bahu dengan cara yang sama ([joint_angles.py:64-66](../../src/features/joint_angles.py#L64-L66)).
3. Panjang torso `S` = jarak Euclid titik tengah bahu ke titik tengah pinggul ([joint_angles.py:67-68](../../src/features/joint_angles.py#L67-L68)).
4. Untuk setiap dari 33 titik: x relatif = (x - x tengah pinggul) dibagi S, y relatif dengan cara sama ([joint_angles.py:69-73](../../src/features/joint_angles.py#L69-L73)). Hasil: 33 x 2 = **66 fitur**.
5. Dipanggil dari pembentuk window ([sliding_window.py:117-119](../../src/features/sliding_window.py#L117-L119)).

**A7b Flip (hanya data training)**

6. Sesudah semua window training terbentuk, tiap window **disalin** lalu dicerminkan ([build_dataset.py:282-288](../../src/features/build_dataset.py#L282-L288)).
7. Pada salinan: tukar sudut kiri-kanan, tukar titik kiri-kanan (x, y, z, visibility), ubah x menjadi 1 - x, hitung ulang 66 fitur relatif ([augmentation.py:12-40](../../src/features/augmentation.py#L12-L40)).
8. Salinan ditambahkan di bawah data asli, jadi data training menjadi **dua kali lipat**: 19.649 menjadi 39.298. Data testing tidak diubah.

### Masuk dan keluar

| | Isi | Contoh nyata (`squat_correct_p1_left45` window pertama, frame 39 sampai 53) |
|---|---|---|
| **Masuk A7a** | 132 rata-rata koordinat satu window | tengah pinggul (0,564155; 0,609444), tengah bahu (0,560148; 0,408448) |
| **Keluar A7a** | 66 fitur relatif | `coord_rel_left_knee_y` = **0,524476**; `coord_rel_nose_x` = **0,441587** |
| **Masuk A7b** | satu window training asli | `left_knee_angle_f0` = 0,714887; `right_knee_angle_f0` = 0,989560; `coord_mean_nose_x` = 0,652930 |
| **Keluar A7b** | window cermin, kelas sama | `left_knee_angle_f0` = **0,989560**; `right_knee_angle_f0` = 0,714887; `coord_mean_nose_x` = **0,347070**; `coord_rel_nose_x` = **-0,441587** |

### Kode inti A7a: koordinat relatif (Persamaan 6 sampai 9)

**Tujuan:** menggeser pusat koordinat ke tengah pinggul dan menyamakan skala dengan panjang torso, sehingga posisi tubuh di gambar dan jarak ke kamera lebih kecil pengaruhnya.

**Kode:** [joint_angles.py:59-74](../../src/features/joint_angles.py#L59-L74)

```python
def compute_relative_coordinates(coord):
    """Koordinat relatif: pusat di tengah pinggul, skala panjang torso (Persamaan 6-9)."""
    # Persamaan 6: titik tengah pinggul
    hip_x = (coord["coord_mean_left_hip_x"] + coord["coord_mean_right_hip_x"]) / 2
    hip_y = (coord["coord_mean_left_hip_y"] + coord["coord_mean_right_hip_y"]) / 2
    # Persamaan 7: titik tengah bahu
    shoulder_x = (coord["coord_mean_left_shoulder_x"] + coord["coord_mean_right_shoulder_x"]) / 2
    shoulder_y = (coord["coord_mean_left_shoulder_y"] + coord["coord_mean_right_shoulder_y"]) / 2
    # Persamaan 8: panjang torso (jarak titik tengah bahu ke titik tengah pinggul)
    scale = ((shoulder_x - hip_x) ** 2 + (shoulder_y - hip_y) ** 2) ** 0.5
    # Persamaan 9: koordinat relatif = (titik - titik tengah pinggul) / panjang torso
    rel = {}
    for name in POSE_LANDMARK_NAMES:
        rel[f"coord_rel_{name}_x"] = (coord[f"coord_mean_{name}_x"] - hip_x) / scale
        rel[f"coord_rel_{name}_y"] = (coord[f"coord_mean_{name}_y"] - hip_y) / scale
    return rel
```

**Urutan baca:** (1) `hip_x, hip_y` = rata-rata x dan y pinggul kiri dan kanan (Persamaan 6). (2) `shoulder_x, shoulder_y` = rata-rata bahu kiri dan kanan (Persamaan 7). (3) `scale = (...) ** 0.5` = akar dari kuadrat selisih = jarak Euclid bahu-pinggul (Persamaan 8). (4) Untuk setiap `name` dari 33 titik, `rel["coord_rel_{name}_x"] = (x - hip_x) / scale` dan sama untuk y (Persamaan 9). (5) Hasilnya kamus 66 nilai. Hanya x dan y yang dipakai.

### Kode inti A7b: flip horizontal (cermin)

**Tujuan:** membuat salinan window seolah orangnya dicermin kiri-kanan: sisi kiri dan kanan bertukar nama dan letak horizontal dibalik. Kelas tidak berubah.

**Kode:** [augmentation.py:12-40](../../src/features/augmentation.py#L12-L40)

```python
def flip_horizontal(df):
    """Cerminkan satu window: tukar sudut dan titik kiri-kanan, x menjadi 1 - x; kelas tidak berubah."""
    out = df.copy()

    # tukar sudut kiri dan kanan
    for left, right in LEFT_RIGHT_ANGLE_PAIRS:
        n_frames = sum(1 for c in df.columns if c.startswith(left + "_f"))
        for f in range(n_frames):
            a, b = f"{left}_f{f}", f"{right}_f{f}"
            out[a], out[b] = df[b], df[a]

    # tukar koordinat landmark kiri dan kanan
    for left, right in LEFT_RIGHT_LANDMARK_PAIRS:
        for axis in ("x", "y", "z", "v"):
            a, b = f"coord_mean_{left}_{axis}", f"coord_mean_{right}_{axis}"
            if a in df.columns:
                out[a], out[b] = df[b], df[a]

    # Persamaan 10: x' = 1 - x
    for name in POSE_LANDMARK_NAMES:
        col = f"coord_mean_{name}_x"
        if col in df.columns:
            out[col] = 1.0 - out[col]

    # hitung ulang koordinat relatif dari koordinat yang sudah dicerminkan
    if f"coord_rel_{POSE_LANDMARK_NAMES[0]}_x" in df.columns:
        out.update(pd.DataFrame(compute_relative_coordinates(out), index=out.index))

    return out
```

**Urutan baca:** (1) `out = df.copy()` bekerja pada salinan. (2) **Tukar sudut:** untuk tiap pasangan (kiri, kanan) dan tiap frame f, `out[a], out[b] = df[b], df[a]` menukar isi dua kolom dalam satu baris. Sudut leher tidak punya pasangan sehingga tetap. (3) **Tukar koordinat:** untuk tiap pasangan landmark dan tiap dari `x, y, z, v`, nilai dua kolom ditukar. Hidung tidak punya pasangan. (4) **Cermin:** `1.0 - out[col]` hanya pada kolom `x`. Kolom `y, z, v` tidak berubah oleh cermin. (5) **Hitung ulang relatif:** `compute_relative_coordinates(out)` dijalankan lagi dari titik yang sudah dicerminkan lalu `out.update(...)` menimpa 66 fitur relatif.

Pasangan kiri-kanan dibuat otomatis dari nama landmark: [joint_angles.py:40-56](../../src/features/joint_angles.py#L40-L56). Ada 16 pasangan titik (mata dalam, mata, mata luar, telinga, mulut, bahu, siku, pergelangan tangan, kelingking, telunjuk, jempol, pinggul, lutut, pergelangan kaki, tumit, ujung kaki) dan hidung tanpa pasangan (16 x 2 + 1 = 33). Ada 5 pasangan sudut (siku, bahu, pinggul, lutut, pergelangan kaki) dan leher tanpa pasangan (5 x 2 + 1 = 11).

### Tabel parameter

| Parameter | Nilai di buku | Letak di buku | Baris kode | Bawaan perintah |
|---|---|---|---|---|
| Pusat koordinat relatif | titik tengah pinggul | 2.2.2.5 [buku hlm 19](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=28) | [joint_angles.py:61-63](../../src/features/joint_angles.py#L61-L63) | - |
| Faktor skala | panjang torso (bahu ke pinggul) | Persamaan (8) [buku hlm 19](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=28) | [joint_angles.py:67-68](../../src/features/joint_angles.py#L67-L68) | - |
| Koordinat yang dipakai | x dan y, dari rata-rata per window | 3.3.3.1 [buku hlm 34](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=43) | [joint_angles.py:71-73](../../src/features/joint_angles.py#L71-L73) | - |
| Jumlah fitur relatif | 66 | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) | [build_dataset.py:127-130](../../src/features/build_dataset.py#L127-L130) | **mati** (produksi `--coord-relative`) |
| Rumus cermin | x' = 1 - x | Persamaan (10) [buku hlm 20](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=29) | [augmentation.py:30-34](../../src/features/augmentation.py#L30-L34) | - |
| Tukar kiri-kanan | pasangan landmark ditukar | “pasangan landmark kiri dan kanan ditukar agar struktur tubuh tetap konsisten” ([buku hlm 20](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=29)) | [augmentation.py:16-28](../../src/features/augmentation.py#L16-L28) | - |
| Flip hanya data training | ya | “hanya diterapkan pada data training” ([buku hlm 20](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=29)) | [build_dataset.py:282-288](../../src/features/build_dataset.py#L282-L288) | **mati** (produksi `--flip-augment`) |
| Jumlah data | 19.649 menjadi 39.298 | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) | [build_dataset.py:287-288](../../src/features/build_dataset.py#L287-L288) | - |
| Hitung ulang relatif setelah cermin | **tidak disebut eksplisit di buku** | - | [augmentation.py:36-38](../../src/features/augmentation.py#L36-L38) | - |

### Angka nyata

| Angka | Nilai | Sumber |
|---|---|---|
| Window training | 19.649 menjadi 39.298 setelah flip (squat 6.365 menjadi 12.730; bench 5.308 menjadi 10.616; deadlift 7.976 menjadi 15.952) | resmi, Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) |
| Window testing | 7.432, tidak berubah | resmi, Tabel 3.4 |
| Pasangan asli dan flip diperiksa | 19.649 pasangan: selisih sudut 0, selisih y/z/v 0, selisih x paling besar 4e-16, selisih relatif paling besar 5e-12 | hitungan tambahan |
| Sudut dari titik yang dicerminkan | pada 2.160 frame, sudut dihitung ulang dari titik cermin = sudut asli yang ditukar (selisih paling besar 4,8e-12 derajat) | hitungan tambahan |
| Titik kiri berada di kanan gambar (x kiri lebih besar dari x kanan) | bahu pada 99,81 persen dan pinggul pada 99,83 persen dari 43.548 frame berlabel | hitungan tambahan |
| Tabel 4.5 (F1 weighted) | squat A 0,9193 / LOPO 0,5114, B 0,9056 / 0,5431, C 0,8884 / 0,5324, **D 0,8818 / 0,5363**; bench A 0,9128 / 0,3433, B 0,9314 / 0,3704, C 0,9186 / 0,4179, **D 0,9148 / 0,4040**; deadlift A 0,9704 / 0,5570, B 0,9434 / 0,5465, C 0,9542 / 0,6181, **D 0,9545 / 0,6118** | resmi, Tabel 4.5 [buku hlm 54](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=63) |
| Arti varian | A = dasar 297 fitur tanpa augmentasi (leaf 1); B = + 66 relatif (363 fitur); C = + flip; D = leaf 4. D dipilih karena LOPO lebih tinggi untuk ketiga latihan | “Varian D dipilih sebagai model akhir untuk mendukung penggunaan pada pengguna baru” ([buku hlm 54](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=63)) |

### Bukti rumus dan cara hitung

**Persamaan (6) sampai (9)** pada buku hlm 19 sama dengan [joint_angles.py:59-74](../../src/features/joint_angles.py#L59-L74). Panjang torso Persamaan (8) adalah **jarak Euclid** (akar jumlah kuadrat selisih), sama dengan `scale = (dx**2 + dy**2) ** 0.5` di kode.

**Contoh mainan (mudah dihitung).** Misal tengah pinggul = (0,5; 0,6) dan tengah bahu = (0,5; 0,4). Maka `S = akar(0^2 + 0,2^2) = 0,2`. Titik (1; 1) menjadi ((1 - 0,5) / 0,2; (1 - 0,6) / 0,2) = **(2,5; 2,0)**. Tengah pinggul menjadi (0; 0). Tengah bahu menjadi (0; -1). Titik (0,7; 0,6) menjadi (1; 0).

**Contoh nyata: titik (window pertama `squat_correct_p1_left45`).**

| Langkah | Hitungan | Hasil |
|---|---|---|
| Pinggul kiri dan kanan | (0,621777; 0,608018) dan (0,506534; 0,610870) | tengah pinggul = ((0,621777 + 0,506534) / 2; (0,608018 + 0,610870) / 2) = **(0,564155; 0,609444)** (Persamaan 6) |
| Bahu kiri dan kanan | (0,654166; 0,411652) dan (0,466131; 0,405243) | tengah bahu = **(0,560148; 0,408448)** (Persamaan 7) |
| Panjang torso | dx = 0,560148 - 0,564155 = -0,004007; dy = 0,408448 - 0,609444 = -0,200996 | S = akar(0,004007^2 + 0,200996^2) = **0,201036** (Persamaan 8) |
| Lutut kiri y = 0,714882 | (0,714882 - 0,609444) / 0,201036 = 0,105438 / 0,201036 | **0,524476** (Persamaan 9; sama dengan nilai tersimpan) |
| Hidung x = 0,652930 | (0,652930 - 0,564155) / 0,201036 = 0,088775 / 0,201036 | **0,441587** (sama dengan nilai tersimpan) |
| Titik (1; 1) | ((1 - 0,564155) / 0,201036; (1 - 0,609444) / 0,201036) | (2,167993; 1,942719) |
| Tengah bahu | (-0,004007 / 0,201036; -0,200996 / 0,201036) | (-0,019932; -0,999801), panjangnya 1,000000 |

Makna angkanya: x relatif 0 berarti tepat di atas pusat pinggul, y relatif positif berarti **di bawah** pinggul, x positif berarti di kanan gambar. Satuannya panjang torso. "Hitungan benar" berarti hitungan tangan memakai rumus buku sama dengan keluaran program dan sama dengan nilai yang tersimpan. Itu bukan bukti bahwa metodenya terbaik.

**Persamaan (10)** pada buku hlm 20: x' = 1 - x. Kode [augmentation.py:30-34](../../src/features/augmentation.py#L30-L34). Buku menurunkannya dari Zhu dan Zhu (2021) yang memakai lebar gambar dikurangi x; karena x sudah dalam rentang 0 sampai 1, lebar gambar sama dengan 1.

**Cermin pada titik (contoh nyata, nilai rata-rata window):**

| Titik | Asli (x; y; z; v) | Cermin (x; y; z; v) | Penjelasan |
|---|---|---|---|
| lutut kiri | (0,636469; 0,714882; 0,403904; 0,982220) | (0,531559; 0,730466; 0,058702; 0,989666) | y, z, v diambil dari lutut **kanan** asli (tukar) dan x = 1 - 0,468441 |
| lutut kanan | (0,468441; 0,730466; 0,058702; 0,989666) | (0,363531; 0,714882; 0,403904; 0,982220) | y, z, v dari lutut kiri asli dan x = 1 - 0,636469 |
| hidung | (0,652930; 0,382498; -0,501528; 0,999965) | (0,347070; 0,382498; -0,501528; 0,999965) | tidak punya pasangan: hanya x yang berubah |

**Cermin pada sudut (contoh nyata, nilai ternormalisasi `_f0`):** sudut ditukar kiri dan kanan **tanpa** rumus 1 - x karena sudut tidak punya arah kiri-kanan.

| Sudut | Asli (kiri; kanan) | Cermin (kiri; kanan) |
|---|---|---|
| siku | (0,750121; 0,509432) | (0,509432; 0,750121) |
| bahu | (0,572563; 0,422632) | (0,422632; 0,572563) |
| pinggul | (0,800761; 0,876573) | (0,876573; 0,800761) |
| lutut | (0,714887; 0,989560) | (0,989560; 0,714887) |
| pergelangan kaki | (0,752220; 0,769964) | (0,769964; 0,752220) |
| leher | 0,233287 | 0,233287 (tetap) |

**Bukti bahwa sudut tidak berubah oleh cermin (angka mentah, frame 60).** Titik kiri: pinggul (0,621440; 0,606766), lutut (0,627518; 0,714949), pergelangan (0,613172; 0,810936). Setelah cermin x' = 1 - x: (0,378560; 0,606766), (0,372482; 0,714949), (0,386828; 0,810936). Vektor di lutut: sebelum BA = (-0,006078; -0,108183) dan BC = (-0,014346; 0,095987). Sesudah BA = (0,006078; -0,108183) dan BC = (0,014346; 0,095987). Hanya tanda x yang berbalik sehingga hasil kali titik (-0,010297) dan panjang vektor sama dan **sudut lutut tetap 168,283926 derajat**. Pada window, sudut itu menjadi sudut lutut **kanan** karena sisi bertukar nama.

**Mengapa tukar dan 1 - x keduanya perlu (kata kunci: urutan kiri-kanan).** Pada video asli titik "kiri" berada di sisi kanan gambar pada 99,8 persen frame (x kiri lebih besar dari x kanan). Contoh lutut asli: kiri 0,636469 lebih besar dari kanan 0,468441.

| Cara | x lutut kiri | x lutut kanan | Urutan kiri-kanan |
|---|---|---|---|
| Asli | 0,636469 | 0,468441 | kiri lebih besar (normal) |
| Hanya 1 - x | 0,363531 | 0,531559 | **terbalik** (letak terbalik, nama salah; seperti orang membelakangi kamera) |
| Hanya tukar nama | 0,468441 | 0,636469 | **terbalik** (nama berganti, letak sama) |
| **Tukar dan 1 - x (dipakai)** | **0,531559** | **0,363531** | kiri lebih besar (**tetap**) |

Dua cara pertama menghasilkan konfigurasi yang hanya ada pada sekitar 0,2 persen frame asli. Cara ketiga mempertahankan susunan tubuh seperti orang yang benar-benar dicerminkan.

### Tanya-jawab A7

| # Pertanyaan | Jawaban lisan | Bukti kode | Bukti buku |
|---|---|---|---|
| **A7.1** Apa itu koordinat relatif dan kenapa dipakai? | Koordinat tiap titik diukur dari tengah pinggul dalam satuan panjang torso. Dengan begitu posisi tubuh di gambar dan jarak ke kamera lebih kecil pengaruhnya. | [joint_angles.py:59-74](../../src/features/joint_angles.py#L59-L74) | 2.2.2.5 “pengaruh tersebut dengan menjadikan titik tengah pinggul sebagai pusat koordinat” ([buku hlm 19](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=28)) |
| **A7.2** Bagaimana rumusnya? | Tengah pinggul dihitung dari rata-rata kedua pinggul dan tengah bahu dari kedua bahu. Panjang torso adalah jarak keduanya. Koordinat relatif adalah titik dikurangi tengah pinggul lalu dibagi panjang torso. | [joint_angles.py:61-73](../../src/features/joint_angles.py#L61-L73) | Persamaan (6) sampai (9) [buku hlm 19](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=28) |
| **A7.3** Kenapa pusat di tengah pinggul dan skala panjang torso? | Itu mengikuti Lee et al. yang memakai pusat tengah pinggul dan jarak bahu ke pinggul sebagai skala. Buku tidak menambah alasan lain. | [joint_angles.py:59-60](../../src/features/joint_angles.py#L59-L60) | “jarak antara titik tengah bahu dan pinggul sebagai faktor skala” ([buku hlm 19](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=28)); alasan lain **tidak ada di buku** |
| **A7.4** Kenapa relatif dihitung dari rata-rata window dan bukan per frame? | Buku menyebut relatif dihitung pada koordinat yang telah dirangkum dalam setiap window. Jadi hitungannya dilakukan sekali per window. | [sliding_window.py:117-119](../../src/features/sliding_window.py#L117-L119) | “bukan pada setiap frame” ([buku hlm 34](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=43)); 2.2.2.5 “pada koordinat yang telah dirangkum dalam setiap sliding window” ([buku hlm 20](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=29)) |
| **A7.5** Kenapa hanya x dan y dan bukan z? | Relatif dihitung pada x dan y saja. Jadi ada 33 titik kali 2 yaitu 66 fitur. | [joint_angles.py:71-73](../../src/features/joint_angles.py#L71-L73) | 3.3.3.1 “nilai koordinat x dan y yang telah dirangkum dalam setiap sliding window” ([buku hlm 34](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=43)); Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) |
| **A7.6** Apa panjang torso sama dengan jarak Euclid? | Ya. Persamaan 8 di buku adalah jarak Euclid antara tengah bahu dan tengah pinggul. Kode menghitungnya sebagai akar jumlah kuadrat selisih. | [joint_angles.py:67-68](../../src/features/joint_angles.py#L67-L68) | Persamaan (8) [buku hlm 19](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=28) |
| **A7.7** Buku tidak menyebut sudut dan relatif dihitung ulang saat flip. Kenapa? | Sudut dan relatif adalah fitur turunan dari titik yang sama. Jadi saat titik dicerminkan keduanya ikut disesuaikan. Sudut ditukar kiri-kanan dan relatif dihitung ulang dari titik cermin. Buku hanya menulis titik ditukar dan 1 minus x. | [augmentation.py:16-21](../../src/features/augmentation.py#L16-L21); [augmentation.py:36-38](../../src/features/augmentation.py#L36-L38) | **tidak ada di buku** (eksplisit); buku hanya [buku hlm 20](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=29); terbukti pada semua 19.649 pasangan (hitungan tambahan) |
| **A7.8** Apa itu flip horizontal dan kenapa dipakai? | Flip mencerminkan data latih kiri dan kanan untuk menambah variasi. Gerakan yang sama terlihat dari sisi lain sehingga jumlah data latih menjadi dua kali. | [augmentation.py:12-40](../../src/features/augmentation.py#L12-L40) | 2.2.2.6 “digunakan untuk menambah variasi data training” ([buku hlm 20](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=29)); Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) |
| **A7.9** Kenapa harus menukar kiri-kanan dan juga 1 minus x? | Cermin sungguhan membalik letak dan menukar sisi. Kalau hanya salah satu dilakukan susunan kiri dan kanan menjadi terbalik seperti orang membelakangi kamera. | [augmentation.py:23-34](../../src/features/augmentation.py#L23-L34) | “Setelah pencerminan dilakukan, pasangan landmark kiri dan kanan ditukar agar struktur tubuh tetap konsisten” ([buku hlm 20](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=29)) |
| **A7.10** Sudut yang ditukar adalah nilai ternormalisasi. Bukankah min dan max kiri dan kanan berbeda? | Betul. Sudut ternormalisasi kiri dan kanan ditukar apa adanya padahal min dan max keduanya tidak sama. Misalnya pergelangan kaki squat kiri 0,06 sampai 179,98 dan kanan 36,20 sampai 179,99. Dampaknya belum kami ukur dan buku tidak membahasnya. | [augmentation.py:16-21](../../src/features/augmentation.py#L16-L21) | **tidak ada di buku**; (hitungan tambahan: 100 derajat pada skala kiri = 0,5555 = setara 116 derajat pada skala kanan) |
| **A7.11** Kenapa x dan y dan z dan visibility ditukar padahal cermin hanya x? | Ada dua pekerjaan berbeda. Menukar kiri dan kanan berlaku untuk keempat nilai karena semuanya milik titik yang berganti nama. Cermin atau 1 minus x hanya untuk x. | [augmentation.py:23-28](../../src/features/augmentation.py#L23-L28); [augmentation.py:30-34](../../src/features/augmentation.py#L30-L34) | **tidak ada di buku** (rinci); Persamaan (10) [buku hlm 20](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=29) |
| **A7.12** Kenapa flip hanya pada data training? | Data testing harus tetap data asli agar mengukur kemampuan pada data nyata. Aplikasi live juga tidak memakai flip. | [build_dataset.py:282-288](../../src/features/build_dataset.py#L282-L288) | “data testing dan data pada implementasi real-time tidak melalui proses augmentasi” ([buku hlm 20](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=29)) |
| **A7.13** Berapa data setelah flip? | Data training menjadi dua kali yaitu 19.649 menjadi 39.298. Testing tetap 7.432. | [build_dataset.py:285-288](../../src/features/build_dataset.py#L285-L288) | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) |
| **A7.14** Apa yang terjadi pada sudut leher dan hidung saat cermin? | Leher dan hidung tidak punya pasangan kiri-kanan. Sudut leher tetap sedangkan pada hidung hanya x yang berubah. | [joint_angles.py:40-56](../../src/features/joint_angles.py#L40-L56) | **tidak ada di buku** |
| **A7.15** Apakah relatif dan flip benar-benar membantu? | Model akhir memberi F1 weighted LOPO lebih tinggi daripada model dasar pada ketiga latihan. Model akhir juga memakai batas daun 4 jadi kenaikan tidak hanya dari dua metode ini. Pada pembagian 70:30 hasilnya tidak selalu naik. | [build_dataset.py:153-158](../../src/features/build_dataset.py#L153-L158) | Tabel 4.5 [buku hlm 54](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=63); “lebih tinggi pada LOPO untuk ketiga latihan” ([buku hlm 54](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=63)) |
| **A7.16** Apakah relatif menghilangkan perbedaan ukuran tubuh orang? | Hanya mengurangi pengaruhnya. Perbedaan proporsi tubuh dan cara bergerak tetap ada sehingga hasil pada orang baru tetap lebih rendah dari 70:30. | [joint_angles.py:59-74](../../src/features/joint_angles.py#L59-L74) | “ukuran tubuh, posisi kamera, dan cara bergerak berbeda dari yang pernah dipelajari model” ([buku hlm 65](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=74)) |
| **A7.17** Apakah kode relatif dan flip ada di Lampiran buku? | Tidak. Lampiran 2 hanya memuat joint angle dan sliding window dan cosine. Relatif dan flip dijelaskan dengan Persamaan 6 sampai 10. | - | Lampiran 2 [buku hlm 73](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=82) |
| **A7.18** Apa itu hip-centered dan scale-invariant? | Hip-centered berarti pusat koordinat di tengah pinggul. Scale-invariant berarti ukuran tubuh tidak lagi memengaruhi angkanya karena dibagi panjang torso. | [joint_angles.py:59-74](../../src/features/joint_angles.py#L59-L74) | “representasi koordinat yang scale-invariant dan tidak bergantung pada global translation” ([buku hlm 20](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=29)) |

### Peta cakupan A7

| Elemen kode atau parameter | Pertanyaan |
|---|---|
| `compute_relative_coordinates` (Persamaan 6 sampai 9) | A7.1, A7.2, A7.3, A7.6, A7.18 |
| Dirangkum per window, hanya x dan y | A7.4, A7.5 |
| `flip_horizontal`: tukar sudut | A7.7, A7.10, A7.14 |
| `flip_horizontal`: tukar koordinat | A7.9, A7.11 |
| `flip_horizontal`: 1 minus x (Persamaan 10) | A7.8, A7.9, A7.11 |
| Hitung ulang relatif setelah cermin | A7.7 |
| Hanya data training | A7.12, A7.13 |
| Manfaat (Tabel 4.5) | A7.15, A7.16 |
| Lampiran | A7.17 |

### Catatan istilah A7

| Istilah | Arti |
|---|---|
| Koordinat relatif | Posisi titik diukur dari tengah pinggul dalam satuan panjang torso. |
| Tengah pinggul | Titik di tengah antara pinggul kiri dan kanan. |
| Panjang torso (S) | Jarak lurus dari tengah bahu ke tengah pinggul. |
| Jarak Euclid | Jarak garis lurus: akar dari jumlah kuadrat selisih x dan selisih y. |
| Hip-centered | Berpusat di pinggul. |
| Scale-invariant | Tidak bergantung pada ukuran (skala). |
| Flip atau cermin | Membalik kiri dan kanan seperti bayangan di cermin. |
| Augmentasi | Menambah data dengan membuat variasi dari data yang ada. |
| Pasangan kiri-kanan | Dua titik atau sudut yang saling berlawanan sisi, misalnya lutut kiri dan lutut kanan. |
| Tukar nama | Mengganti isi kolom kiri dengan kolom kanan dan sebaliknya. |
| LOPO | Leave-One-Participant-Out: melatih tanpa satu peserta lalu menguji pada peserta itu. |


## A8 Random Forest dan penghitungan akurasi

**Kotak Gambar 3.2:** 13 Pelatihan Random Forest per latihan (bench press, squat, deadlift). **Buku:** Random Forest 2.2.1.3 [buku hlm 13](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=22), model per latihan [buku hlm 32](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=41), Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45), scikit-learn [buku hlm 22](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=31), F1 dan Persamaan (11) [buku hlm 21](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=30), hasil Tabel 4.1 [buku hlm 47](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=56), Tabel 4.2 [buku hlm 48](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=57), varian Tabel 4.5 [buku hlm 54](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=63). **Kode utama:** [train_model.py:90-106](../../src/training/train_model.py#L90-L106), [train_model.py:123-138](../../src/training/train_model.py#L123-L138).

**Hal penting:** seluruh Random Forest dan metrik (accuracy, precision, recall, F1, confusion matrix) adalah **library scikit-learn**. Kita hanya menyiapkan data, memanggil fungsinya, dan membaca hasilnya. Bila ditanya "algoritmanya ditulis sendiri?", jawabannya tidak.

### Pertanyaan pembuka

**Dosen:** "Bagaimana model dilatih dan bagaimana akurasinya dihitung?"

> **Lisan:** Untuk tiap latihan dilatih satu Random Forest dari library scikit-learn dengan 100 pohon. Masukannya 363 fitur dan keluarannya enam kelas. Model diuji pada data testing lalu dihitung accuracy dan precision dan recall dan F1 weighted. Scaler dan Random Forest disimpan dalam satu berkas model.

### Alur (tahap offline)

1. Baca tabel training dan testing hasil A7 ([train_model.py:33-43](../../src/training/train_model.py#L33-L43)). Kolom fitur = semua kolom selain 15 kolom keterangan ([build_dataset.py:28-32](../../src/features/build_dataset.py#L28-L32)).
2. Pastikan kolom fitur training dan testing sama ([train_model.py:82-84](../../src/training/train_model.py#L82-L84)).
3. Buat `RandomForestClassifier` dengan 100 pohon, `min_samples_leaf`, `class_weight="balanced"`, `random_state=42` lalu `fit` pada training ([train_model.py:90-97](../../src/training/train_model.py#L90-L97)).
4. `predict` pada testing lalu hitung accuracy, precision, recall, dan F1 dengan rata-rata berbobot ([train_model.py:99-106](../../src/training/train_model.py#L99-L106)).
5. Cetak laporan per kelas dan buat confusion matrix ([train_model.py:114-119](../../src/training/train_model.py#L114-L119)).
6. Gabungkan scaler dari A5 dan Random Forest menjadi satu `Pipeline` lalu simpan sebagai `*_rf.pkl` ([train_model.py:123-138](../../src/training/train_model.py#L123-L138)). Berkas scaler sementara dihapus.
7. Simpan catatan hasil `*_evaluation.json` dan gambar `*_confusion_matrix.png` ([train_model.py:140-162](../../src/training/train_model.py#L140-L162)).

### Masuk dan keluar

| | Isi | Contoh nyata (squat) |
|---|---|---|
| **Masuk** | `squat_train.csv` (12.730 baris, 363 fitur) dan `squat_test.csv` (2.477 baris) | enam kelas |
| **Keluar** | `squat_rf.pkl` (scaler + 100 pohon), `squat_evaluation.json`, `squat_confusion_matrix.png` | accuracy 0,8845; F1 weighted **0,8818**; F1 macro 0,8805 |

### Kode inti 1: melatih dan mengukur

**Tujuan:** membuat model Random Forest, melatihnya pada data training, menebak kelas data testing, lalu menghitung metrik. Semua fungsi di sini adalah milik scikit-learn.

**Kode:** [train_model.py:90-106](../../src/training/train_model.py#L90-L106)

```python
    # Random Forest (Tabel 3.4): jumlah pohon, min_samples_leaf, class_weight, seed
    model = RandomForestClassifier(
        n_estimators=args.n_estimators,
        min_samples_leaf=args.min_samples_leaf,
        class_weight="balanced",
        random_state=args.random_state,
    )
    model.fit(X_train, y_train)

    # uji pada data test
    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, average="weighted", zero_division=0)
    recall = recall_score(y_test, y_pred, average="weighted", zero_division=0)
    # Persamaan 11: F1 berbobot
    f1 = f1_score(y_test, y_pred, average="weighted", zero_division=0)
```

**Urutan baca:** (1) `RandomForestClassifier(...)` membuat model berisi 100 pohon keputusan. `n_estimators` jumlah pohon, `min_samples_leaf` jumlah minimal sampel pada satu daun, `class_weight="balanced"` memberi bobot lebih pada kelas yang sampelnya sedikit, `random_state` mengunci keacakan. (2) `model.fit(X_train, y_train)` melatih pohon-pohonnya dari fitur dan kelas data training. (3) `y_pred = model.predict(X_test)` menebak kelas data testing. (4) `accuracy_score` = persentase tebakan benar. (5) `precision_score`, `recall_score`, dan `f1_score` dengan `average="weighted"` menghitung nilai per kelas lalu merata-ratakannya dengan bobot jumlah sampel kelas itu. `zero_division=0` mencegah galat bila kelas tidak pernah ditebak.

### Kode inti 2: menyimpan scaler dan model sebagai satu berkas

**Tujuan:** memastikan aplikasi memakai **scaler yang sama** dengan pelatihan karena keduanya disimpan menjadi satu `Pipeline`.

**Kode:** [train_model.py:123-138](../../src/training/train_model.py#L123-L138)

```python
    # scaler dan Random Forest digabung jadi satu berkas model
    scaler_path = MODELS_DIR / f"{args.exercise}_scaler.pkl"
    if not scaler_path.exists():
        print(f"[error] {scaler_path} tidak ada -- jalankan dulu build_dataset.py {args.exercise}.")
        return
    with open(scaler_path, "rb") as f:
        scaler = pickle.load(f)
    pipeline = Pipeline([("scaler", scaler), ("rf", model)])

    model_path = MODELS_DIR / f"{args.exercise}_rf.pkl"
    with open(model_path, "wb") as f:
        pickle.dump(pipeline, f)
    print(f"\n[ok] model (scaler+RF digabung 1 pipeline) disimpan: {model_path}")

    scaler_path.unlink()  # scaler sudah ada di dalam model
    print(f"[ok] {scaler_path.name} dihapus (sudah nempel di dalam {model_path.name})")
```

**Urutan baca:** (1) Scaler hasil A5 dibaca dari berkas sementara. (2) `Pipeline([("scaler", scaler), ("rf", model)])` menyusun dua langkah berurutan: ubah sudut ke 0 sampai 1 lalu klasifikasi. (3) `pickle.dump` menyimpan seluruh paket sebagai `*_rf.pkl`. (4) `scaler_path.unlink()` menghapus berkas scaler sementara karena sudah ada di dalam model. Karena itu menjalankan `train_model.py` dua kali berturut-turut tanpa `build_dataset.py` akan galat.

### Kode inti 3: membaca tabel training dan testing

**Tujuan:** memuat tabel hasil A7 dan memisahkan fitur (`X`) dari kelas (`y`).

**Kode:** [train_model.py:33-43](../../src/training/train_model.py#L33-L43)

```python
def load_split(exercise, split_name):
    path = SPLITS_DIR / f"{exercise}_{split_name}.csv"
    if not path.exists():
        raise FileNotFoundError(
            f"{path} tidak ada -- jalankan dulu: python src/features/build_dataset.py {exercise}"
        )
    df = pd.read_csv(path)
    feat_cols = [c for c in df.columns if c not in META_COLUMNS]
    X = df[feat_cols]
    y = df["class"]
    return X, y, feat_cols
```

**Urutan baca:** (1) Jalur berkas dibentuk dari nama latihan dan sisi (`train` atau `test`). (2) Bila berkas tidak ada, muncul pesan agar menjalankan `build_dataset.py` dulu. (3) `feat_cols` = semua kolom yang bukan kolom keterangan. (4) `X` = tabel fitur dan `y` = kolom `class`.

### Tabel parameter

| Parameter | Nilai di buku | Letak di buku | Baris kode | Bawaan perintah |
|---|---|---|---|---|
| Jumlah pohon | 100 | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) | [train_model.py:69-70](../../src/training/train_model.py#L69-L70), [train_model.py:92](../../src/training/train_model.py#L92) | 100 |
| `min_samples_leaf` | 4 | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) | [train_model.py:71-73](../../src/training/train_model.py#L71-L73) | **1** (produksi `--min-samples-leaf 4`) |
| `class_weight` | balanced | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) | [train_model.py:94](../../src/training/train_model.py#L94) | tetap `balanced` |
| `random_state` | 42 | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) | [train_model.py:74](../../src/training/train_model.py#L74), [train_model.py:95](../../src/training/train_model.py#L95) | 42 |
| Rata-rata metrik | weighted | 4.1.1 [buku hlm 47](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=56) | [train_model.py:103-106](../../src/training/train_model.py#L103-L106) | weighted |
| Parameter lain | tidak disebut | - | bawaan scikit-learn: `max_features` sqrt, `max_depth` tanpa batas, `criterion` gini, `bootstrap` benar | - |
| Jumlah fitur dan kelas | 363 dan enam kelas | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45); “Setiap model mengklasifikasikan enam kelas yang terdiri dari tiga kondisi postur dan dua fase gerakan” ([buku hlm 32](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=41)) | [train_model.py:86-87](../../src/training/train_model.py#L86-L87) | - |

Ingat: tanpa `--min-samples-leaf 4` model yang keluar bukan model produksi.

### Angka nyata

| Angka | Nilai | Sumber |
|---|---|---|
| Tabel 4.1 (data testing) | squat 2.477: accuracy 0,8845, precision (w) 0,8953, recall (w) 0,8845, **F1 weighted 0,8818**, F1 macro 0,8805. bench 1.868: 0,9160; 0,9221; 0,9160; **0,9148**; 0,9113. deadlift 3.087: 0,9550; 0,9564; 0,9550; **0,9545**; 0,9504. gabungan 7.432: 0,9217; 0,9274; 0,9217; **0,9203**; 0,9141 | resmi, Tabel 4.1 [buku hlm 47](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=56) |
| Jumlah data | squat 12.730 training dan 2.477 testing; bench 10.616 dan 1.868; deadlift 15.952 dan 3.087 (training setelah flip) | `*_evaluation.json` (hitungan tambahan); sama dengan Tabel 3.2 |
| Recall terendah | knee inward eccentric 0,590; arms spread eccentric 0,719; back round eccentric 0,813. F1 fase eksentrik lebih rendah dari konsentrik pada 8 dari 9 pasangan | resmi, “nilai recall terendah pada masing-masing latihan terdapat pada kelas knee inward eccentric (0,590), arms spread eccentric (0,719), dan backround eccentric (0,813)” ([buku hlm 48](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=57)) |
| Model akhir | 100 pohon, daun minimal 4, bobot balanced, seed 42, 363 fitur, 6 kelas. Kedalaman rata-rata pohon 18,2 (squat), 18,3 (bench), 20,9 (deadlift) | hitungan tambahan (dari `*_rf.pkl`) |
| Porsi kepentingan fitur (sudut / rata-rata koordinat / relatif) | squat 25,3 / 46,9 / 27,8 persen; bench 37,5 / 38,4 / 24,1; deadlift 23,8 / 50,8 / 25,4. **Koordinat total 62,5 sampai 76,2 persen** | hitungan tambahan; jangan klaim "berbasis sudut" |
| Hasil orang yang ditahan (LOPO) | F1 weighted turun dari 0,88 sampai 0,95 menjadi 0,40 sampai 0,61 | resmi, [buku hlm 65](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=74) |
| Uji ulang 17 Nov | dataset, scaler, metrik, dan prediksi hasil bangun ulang **identik** dengan berkas resmi (selisih 0; prediksi 100 persen sama). Waktu latih 33 sampai 48 detik per latihan | hitungan tambahan |

### Bukti rumus dan cara hitung

**Persamaan (11)** buku hlm 21: F1 = 2 x Precision x Recall / (Precision + Recall). Rumus ini untuk **satu kelas**. `f1_score` dari scikit-learn memakainya untuk tiap kelas lalu merata-ratakan sesuai `average`.

**Contoh 1: accuracy, precision, recall, F1 satu kelas (squat kneeinward eccentric, dari confusion matrix).** Dari 283 window kelas itu, 167 ditebak benar (TP), 116 ditebak kelas lain (FN: 65 dikira correct eccentric, 50 dikira kneeinward concentric, 1 dikira backbend eccentric, tidak ada lagi). Kelas lain yang salah ditebak sebagai kneeinward eccentric ada 5 window (FP). Jadi model menyebut kelas ini sebanyak 167 + 5 = 172 kali.

| Metrik | Hitungan | Hasil |
|---|---|---|
| Precision | TP / (TP + FP) = 167 / (167 + 5) = 167 / 172 | **0,970930** |
| Recall | TP / (TP + FN) = 167 / (167 + 116) = 167 / 283 | **0,590106** |
| F1 (Persamaan 11) | 2 x 0,970930 x 0,590106 / (0,970930 + 0,590106) = 1,145904 / 1,561036 | **0,734066** |
| Accuracy squat | benar / total = 2.191 / 2.477 (286 salah) | **0,884538** |

Nilai ini sama dengan Tabel 4.2 buku (0,971; 0,590; 0,734).

**Contoh 2: F1 macro dan F1 weighted (squat, enam kelas).**

| Kelas | F1 | Jumlah window | F1 x jumlah |
|---|---|---|---|
| backbend concentric | 0,907662 | 517 | 469,26 |
| backbend eccentric | 0,958580 | 163 | 156,25 |
| correct concentric | 0,922794 | 570 | 525,99 |
| correct eccentric | 0,910194 | 378 | 344,05 |
| kneeinward concentric | 0,849716 | 566 | 480,94 |
| kneeinward eccentric | 0,734066 | 283 | 207,74 |
| **Jumlah** | 5,283012 | 2.477 | 2.184,24 |

F1 macro = 5,283012 / 6 = **0,8805** (rata-rata biasa; semua kelas sama penting). F1 weighted = 2.184,24 / 2.477 = **0,8818** (kelas dengan lebih banyak window berbobot lebih besar). Keduanya muncul di Tabel 4.1. **Beda dengan "F1 biasa":** F1 biasa adalah F1 satu kelas (Persamaan 11, ada di Tabel 4.2). Macro dan weighted adalah cara **merata-ratakan** F1 antar kelas. Micro sama dengan accuracy dan tidak dipakai.

**Contoh 3: kenapa recall (w) sama dengan accuracy.** Recall (w) = jumlah dari (jumlah kelas / total) x (TP kelas / jumlah kelas) = jumlah TP semua kelas / total = accuracy. Pada squat keduanya 0,8845.

**Contoh 4: F1 gabungan.** Angka gabungan 0,9203 dihitung dari **seluruh** 7.432 window testing dalam satu perhitungan, bukan rata-rata dari tiga F1 per latihan (“bukan dari rata-rata nilai F1 weighted setiap latihan” ([buku hlm 48](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=57))).

**Ko et al.** menghitung F1 dengan rata-rata harmonik (Persamaan 8 makalah halaman 195844) dan melaporkan hasil dengan **weighted average** (halaman 195847). F1 weighted kita sejalan dengan Ko.

### Tanya-jawab A8

| # Pertanyaan | Jawaban lisan | Bukti kode | Bukti buku |
|---|---|---|---|
| **A8.1** Apa itu Random Forest dan kenapa dipakai? | Random Forest adalah kumpulan pohon keputusan yang hasil tebakannya digabung. Ia dipakai karena dapat mengklasifikasikan postur dengan akurasi tinggi dan Ko et al. juga memakainya. | [train_model.py:91-96](../../src/training/train_model.py#L91-L96) | 2.2.1.3 “Random Forest dapat digunakan untuk mengklasifikasikan postur dengan tingkat akurasi yang tinggi” ([buku hlm 13](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=22)); Ko 2.2.3.1 [buku hlm 22](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=31) |
| **A8.2** Kenapa satu model per latihan? | Setiap latihan punya tiga kondisi postur dan dua fase sehingga enam kelas. Karena kelasnya berbeda tiap latihan maka dibuat satu model untuk masing-masing. | [train_model.py:66-68](../../src/training/train_model.py#L66-L68) | “Model Random Forest disimpan terpisah untuk setiap latihan” ([buku hlm 32](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=41)) |
| **A8.3** Apa saja parameter Random Forest dan nilainya? | Seratus pohon dan daun minimal empat sampel dan bobot kelas seimbang dan seed 42. Parameter lain memakai bawaan scikit-learn. | [train_model.py:91-96](../../src/training/train_model.py#L91-L96) | Tabel 3.4 [buku hlm 36](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=45) |
| **A8.4** Kenapa `min_samples_leaf` 4? | Batas daun empat dipakai sebagai regularisasi supaya pohon tidak terlalu mengikuti detail data training. Varian itu dipilih karena F1 LOPO-nya lebih tinggi. | [train_model.py:71-73](../../src/training/train_model.py#L71-L73) | “batas minimum sampel daun sebesar 4 sebagai regularisasi agar pohon tidak terlalu mengikuti detail data training” ([buku hlm 54](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=63)) |
| **A8.5** Kenapa 100 pohon dan `balanced`? | Seratus adalah nilai bawaan scikit-learn. Bobot `balanced` menyeimbangkan kelas yang sampelnya lebih sedikit. Alasan memilihnya tidak ada di buku dan perbandingan nilai lain belum kami lakukan. | [train_model.py:69-70](../../src/training/train_model.py#L69-L70); [train_model.py:94](../../src/training/train_model.py#L94) | **tidak ada di buku** |
| **A8.6** Apakah Random Forest ditulis sendiri? | Tidak. Seluruhnya library scikit-learn. Kami menyiapkan data lalu memanggil fungsinya dan menghitung hasilnya. | [train_model.py:12-21](../../src/training/train_model.py#L12-L21) | “Scikit-learn digunakan untuk implementasi algoritma Random Forest dalam proses klasifikasi postur” ([buku hlm 22](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=31)) |
| **A8.7** Bagaimana alur latih dan ujinya? | Tabel training dan testing dibaca lalu model dilatih pada training. Sesudah itu model menebak testing dan hasilnya dibandingkan dengan kelas sebenarnya. | [train_model.py:77-106](../../src/training/train_model.py#L77-L106) | 2.1.5 [buku hlm 11](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=20) |
| **A8.8** Apa itu accuracy, precision, recall, dan F1? | Accuracy adalah persentase tebakan benar. Precision adalah dari yang ditebak suatu kelas berapa yang benar. Recall adalah dari yang sebenarnya kelas itu berapa yang ditemukan. F1 menggabungkan precision dan recall. | [train_model.py:102-106](../../src/training/train_model.py#L102-L106) | Persamaan (11) [buku hlm 21](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=30); [buku hlm 20](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=29) |
| **A8.9** Apa beda F1 weighted dan F1 macro? | Keduanya merata-ratakan F1 antar kelas. Macro memberi bobot sama untuk semua kelas dan weighted memberi bobot sesuai jumlah window tiap kelas. | [train_model.py:103-106](../../src/training/train_model.py#L103-L106) | 4.1.1 “F1 weighted memperhitungkan jumlah sampel setiap kelas dalam perhitungannya, sedangkan F1 macro menghitung rata-rata F1-score seluruh kelas dengan bobot yang sama” ([buku hlm 47](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=56)) |
| **A8.10** Kenapa F1 weighted yang dipakai sebagai angka utama? | F1 dipakai sebagai indikator utama karena menyeimbangkan precision dan recall. Pembobotan mengikuti Ko et al. yang melaporkan weighted average. Tabel 4.1 juga memuat F1 macro. | [train_model.py:105-106](../../src/training/train_model.py#L105-L106) | 2.2.2.7 “F1-score menjadi indikator utama karena mempertimbangkan keseimbangan antara precision dan recall” ([buku hlm 21](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=30)); Ko halaman 195847 |
| **A8.11** Apa itu F1 biasa? | F1 biasa adalah F1 untuk satu kelas yaitu Persamaan 11. Angkanya ada pada Tabel 4.2 per kelas. | [train_model.py:114-117](../../src/training/train_model.py#L114-L117) | Persamaan (11) [buku hlm 21](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=30); Tabel 4.2 [buku hlm 48](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=57) |
| **A8.12** Berapa hasil akhirnya? | F1 weighted squat 0,8818 dan bench press 0,9148 dan deadlift 0,9545. Gabungan seluruh data testing 0,9203. | [train_model.py:108-112](../../src/training/train_model.py#L108-L112) | Tabel 4.1 [buku hlm 47](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=56) |
| **A8.13** Kelas mana yang paling lemah? | Recall terendah ada pada knee inward eccentric 0,590 dan arms spread eccentric 0,719 dan back round eccentric 0,813. F1 fase eksentrik lebih rendah pada 8 dari 9 pasangan kelas. | [train_model.py:114-117](../../src/training/train_model.py#L114-L117) | Tabel 4.2 [buku hlm 48](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=57) |
| **A8.14** Apakah hasil 70:30 menggambarkan performa pada orang baru? | Tidak. Peserta yang sama ada di training dan testing. Pada orang yang ditahan dari data latih F1 weighted turun menjadi 0,40 sampai 0,61. | [build_dataset.py:199-211](../../src/features/build_dataset.py#L199-L211) | [buku hlm 65](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=74); [buku hlm 49](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=58) |
| **A8.15** Fitur apa yang paling berpengaruh? | Bila ditanya porsinya sudut 24 sampai 38 persen dan koordinat 62 sampai 76 persen. Jadi kami tidak mengklaim model hanya berbasis sudut. | [train_model.py:97](../../src/training/train_model.py#L97) | **tidak ada di buku**; hitungan tambahan dari model |
| **A8.16** Kenapa scaler dan model digabung satu berkas? | Supaya aplikasi memakai scaler yang sama dengan pelatihan. Satu berkas juga mencegah salah pasang. | [train_model.py:123-138](../../src/training/train_model.py#L123-L138) | “Scaler pada setiap model digunakan kembali saat aplikasi dijalankan agar normalisasi mengikuti parameter training” ([buku hlm 32](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=41)) |
| **A8.17** Bagaimana dijamin kolom fitur latih dan uji sama? | Kode memeriksa daftar kolom keduanya. Bila beda program berhenti dengan pesan galat. | [train_model.py:82-84](../../src/training/train_model.py#L82-L84) | **tidak ada di buku** |
| **A8.18** Apa itu confusion matrix? | Tabel jumlah tebakan terhadap kelas sebenarnya. Baris adalah kelas sebenarnya dan kolom adalah tebakan. Angka di diagonal adalah tebakan benar. | [train_model.py:119](../../src/training/train_model.py#L119); [train_model.py:46-63](../../src/training/train_model.py#L46-L63) | Gambar 4.1 sampai 4.3 [buku hlm 49](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=58) |
| **A8.19** Apakah hasil latih bisa diulang? | Bisa. Dengan seed 42 dan data yang sama hasil latih ulang kami sama persis dengan berkas resmi. | [train_model.py:74](../../src/training/train_model.py#L74) | **tidak ada di buku**; hitungan tambahan (17 Nov) |
| **A8.20** Apakah kode pelatihan ada di Lampiran buku? | Tidak. Lampiran 2 hanya memuat perhitungan joint angle dan sliding window dan cosine. | - | Lampiran 2 [buku hlm 73](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=82) dan [buku hlm 74](../../docs/SKRIPSI%20AKHIR_c14230133_%20Timothy%20Jonathan%20David%20Teguh.pdf#page=83) |

### Peta cakupan A8

| Elemen kode atau parameter | Pertanyaan |
|---|---|
| `load_split` dan pemeriksaan kolom | A8.7, A8.17 |
| `RandomForestClassifier` (pohon, daun, bobot, seed) | A8.1, A8.3, A8.4, A8.5, A8.19 |
| `fit` dan `predict` | A8.6, A8.7 |
| accuracy, precision, recall, F1 | A8.8, A8.9, A8.10, A8.11 |
| Hasil Tabel 4.1 dan 4.2 | A8.12, A8.13 |
| Hasil 70:30 lawan orang baru | A8.14 |
| Kepentingan fitur | A8.15 |
| `Pipeline` dan penyimpanan | A8.16 |
| Confusion matrix | A8.18 |
| Library scikit-learn | A8.6 |
| Lampiran | A8.20 |

### Catatan istilah A8

| Istilah | Arti |
|---|---|
| Random Forest | Banyak pohon keputusan yang hasilnya digabung dengan pemungutan suara. |
| Pohon keputusan | Aturan bertingkat "jika sudut ini lebih dari itu maka ke kiri". |
| Daun (leaf) | Ujung pohon yang menghasilkan keputusan. `min_samples_leaf` = sampel minimal di satu daun. |
| Regularisasi | Pembatasan agar model tidak terlalu menghafal data latih. |
| `class_weight balanced` | Bobot kelas disesuaikan kebalikan jumlah sampelnya. |
| Seed (`random_state`) | Angka awal pengacakan. Seed sama menghasilkan hasil sama. |
| TP, FP, FN | Benar-positif (ditebak kelas ini dan benar), salah-positif (ditebak kelas ini tetapi salah), salah-negatif (sebenarnya kelas ini tetapi tidak ditemukan). |
| Precision | TP dibagi (TP + FP). |
| Recall | TP dibagi (TP + FN). |
| F1 | Rata-rata harmonik precision dan recall untuk satu kelas. |
| Macro, weighted, micro | Cara merata-ratakan F1 antar kelas: sama rata, berbobot jumlah sampel, atau gabungan semua (sama dengan accuracy). |
| (w) | Tanda berbobot (weighted) pada Tabel 4.1. |
| Confusion matrix | Tabel tebakan lawan kelas sebenarnya. |
| LOPO | Melatih tanpa satu peserta lalu menguji pada peserta itu. |
| Pipeline | Paket langkah berurutan (scaler lalu Random Forest) yang disimpan bersama. |
| Pickle (`.pkl`) | Format berkas untuk menyimpan objek Python. |


## Lampiran

Bagian ini cadangan. **L1** rumus beserta contoh hitung ringkas. **L2** hasil uji ulang 17 November. **L3** cuplikan kode bila tautan tidak bisa diklik. Cara membuka berkas bila tautan gagal: tekan **Ctrl+P**, ketik nama berkas, Enter, lalu **Ctrl+G** dan nomor baris.

### L1 Rumus dan contoh hitung ringkas

| Persamaan (buku) | Rumus | Kode | Contoh angka | Bagian |
|---|---|---|---|---|
| (1) hlm 15 | sudut di B = arccos( BA . BC / (panjang BA x panjang BC) ), diubah ke derajat | [joint_angles.py:84-97](../../src/features/joint_angles.py#L84-L97) | lutut kiri frame 60: cosinus -0,979166 menjadi **168,283926** derajat | [A3](#a3-joint-angle-11-sudut-dan-joint-coordinate) |
| (2) hlm 17 | swl = fps x t | [sliding_window.py:85](../../src/features/sliding_window.py#L85) | 30,006233 x 0,5 = 15,003 menjadi **15 frame** | [A6](#a6-sliding-window-dan-fitur-per-window) |
| (3) hlm 17 | swm = Frames - swl + 1 (kode: panjang run) | [sliding_window.py:96](../../src/features/sliding_window.py#L96) | run 60 frame: 60 - 15 + 1 = **46 window** | [A6](#a6-sliding-window-dan-fitur-per-window) |
| (5) hlm 18 | nilai baru = (nilai - min) / (max - min) | [window_scaler.py:37-38](../../src/features/window_scaler.py#L37-L38) | (168,283926 - 39,220008) / 140,777856 = **0,916791** | [A5](#a5-normalisasi-min-max-pada-sudut) |
| (6) hlm 19 | tengah pinggul = (pinggul kiri + pinggul kanan) / 2 | [joint_angles.py:61-63](../../src/features/joint_angles.py#L61-L63) | (0,621777 + 0,506534) / 2 = **0,564155** (x) | [A7](#a7-koordinat-relatif-dan-flip-horizontal) |
| (7) hlm 19 | tengah bahu = (bahu kiri + bahu kanan) / 2 | [joint_angles.py:64-66](../../src/features/joint_angles.py#L64-L66) | (0,654166 + 0,466131) / 2 = **0,560148** (x) | [A7](#a7-koordinat-relatif-dan-flip-horizontal) |
| (8) hlm 19 | S = jarak Euclid tengah bahu ke tengah pinggul | [joint_angles.py:67-68](../../src/features/joint_angles.py#L67-L68) | akar(0,004007^2 + 0,200996^2) = **0,201036** | [A7](#a7-koordinat-relatif-dan-flip-horizontal) |
| (9) hlm 19 | titik relatif = (titik - tengah pinggul) / S | [joint_angles.py:69-73](../../src/features/joint_angles.py#L69-L73) | lutut kiri y: (0,714882 - 0,609444) / 0,201036 = **0,524476** | [A7](#a7-koordinat-relatif-dan-flip-horizontal) |
| (10) hlm 20 | x' = 1 - x | [augmentation.py:30-34](../../src/features/augmentation.py#L30-L34) | hidung x: 1 - 0,652930 = **0,347070** | [A7](#a7-koordinat-relatif-dan-flip-horizontal) |
| (11) hlm 21 | F1 = 2 x Precision x Recall / (Precision + Recall) | [train_model.py:105-106](../../src/training/train_model.py#L105-L106) | 2 x 0,970930 x 0,590106 / (0,970930 + 0,590106) = **0,734066** | [A8](#a8-random-forest-dan-penghitungan-akurasi) |

Persamaan (4) dan (12) dipakai pada tahap live dan evaluasi repetisi, jadi dibahas di berkas live.

Rumus lain yang sering diminta dihitung:

| Hitungan | Cara | Contoh |
|---|---|---|
| Accuracy | benar / total | 2.191 / 2.477 = 0,8845 |
| Precision satu kelas | TP / (TP + FP) | 167 / 172 = 0,970930 |
| Recall satu kelas | TP / (TP + FN) | 167 / 283 = 0,590106 |
| F1 macro | rata-rata biasa F1 per kelas | 5,283012 / 6 = 0,8805 |
| F1 weighted | jumlah (F1 kelas x jumlah window kelas) / total window | 2.184,24 / 2.477 = 0,8818 |
| Padding kotak | 0,75 x lebar atau tinggi, tiap sisi | kotak 240 kali 600 menjadi 600 kali 1500 |
| Pembagian testing | target = total x 0,3; unit terbesar dulu ke sisi dengan kekurangan lebih besar | 200 frame: training 140 dan testing 60 |
| Proporsi testing window | window testing / window total | 7.432 / 27.081 = 27,4 persen |

### L2 Hasil uji ulang seluruh fitur (17 November 2026)

Kode hanya diubah pada komentar dan teks cetak. Pengujian dilakukan di folder sementara dan tidak menyentuh data atau model resmi.

| Uji | Hasil |
|---|---|
| Struktur kode (AST) lawan versi terakhir yang di-commit | identik pada 10 berkas; 3 berkas berbeda hanya pada teks cetak yang sengaja diganti; seluruh 52 berkas Python terkompilasi; semua berkas JavaScript lolos pemeriksaan sintaks |
| Ekstraksi ulang satu video (`squat_correct_p1_left45`) | 467 frame; selisih landmark terhadap berkas resmi 0,0; waktu sekitar 32 detik |
| Alat label `--auto-only` pada salinan | berjalan; menghasilkan 144 kolom dengan `label_source` = auto (ditolak pembuat dataset) |
| `migrate_labels.py --dry-run` | berjalan; tebakan cocok 60,3 persen dari 44.372 frame berlabel; tidak menulis berkas |
| `build_dataset.py` tiga latihan (perintah README) | dataset training dan testing **identik** dengan berkas resmi (selisih 0); scaler sama; konfigurasi fitur sama; waktu 70 sampai 108 detik |
| `train_model.py` tiga latihan (perintah README) | evaluasi **identik** (accuracy, precision, recall, F1, confusion matrix); prediksi 100 persen sama; waktu 33 sampai 48 detik |
| Aplikasi web (tahap live) | diuji terpisah; hasilnya dicatat di berkas live |

### L3 Cuplikan kode cadangan

Semua cuplikan di bawah disalin otomatis dari berkas kode dan sama persis.

#### A1 Ekstraksi

**extract_landmarks.py: mencari video, folder hasil, proses satu video, perintah utama**

**Kode:** [extract_landmarks.py:28-38](../../client_pipeline/scripts/extract_landmarks.py#L28-L38)

```python
def find_videos(inputs):
    videos = []
    for raw in inputs:
        p = Path(raw)
        if p.is_dir():
            videos.extend(sorted(p.rglob("*.mp4")))
        elif p.is_file():
            videos.append(p)
        else:
            print(f"[skip] path tidak ditemukan: {p}")
    return videos
```

**Kode:** [extract_landmarks.py:107-113](../../client_pipeline/scripts/extract_landmarks.py#L107-L113)

```python
def _relative_output_subpath(video_path, exercise):
    exercise_root = RAW_VIDEOS_DIR / exercise
    try:
        rel = video_path.resolve().relative_to(exercise_root.resolve())
    except ValueError:
        rel = Path(video_path.name)
    return rel.with_suffix(".csv")
```

**Kode:** [extract_landmarks.py:116-151](../../client_pipeline/scripts/extract_landmarks.py#L116-L151)

```python
def process_video(video_path, out_dir, min_detection_confidence, min_tracking_confidence, force=False,
                   yolo_confidence=0.7, crop_padding=0.75):
    try:
        # keterangan (latihan, postur, sudut kamera) dibaca dari nama berkas video
        meta = parse_video_filename(video_path)
    except FilenameParseError as e:
        print(f"[skip] {e}")
        return None

    out_path = Path(out_dir) / meta["exercise"] / _relative_output_subpath(video_path, meta["exercise"])
    if out_path.exists() and not force:
        print(f"[skip] {out_path.name} sudah ada, pakai --force utk ekstrak ulang")
        return None

    print(f"[extract] {video_path.name} (exercise={meta['exercise']}, "
          f"posture_class={meta['posture_class']}, camera_angle={meta['camera_angle']}, "
          f"take={meta['take']})")

    df, fps = extract_one_video(video_path, min_detection_confidence, min_tracking_confidence,
                                 yolo_confidence=yolo_confidence, crop_padding=crop_padding)
    for key, value in meta.items():
        df[key] = value
    df["fps"] = fps

    # urutan kolom: keterangan video, lalu 132 kolom landmark
    ordered_cols = (
        ["exercise", "posture_class", "participant_id", "camera_angle", "take",
         "source_video", "fps", "frame_idx", "timestamp_sec"]
        + LANDMARK_COLUMNS
    )
    df = df[ordered_cols]
    atomic_write_csv(df, out_path)

    detected = df[LANDMARK_COLUMNS[0]].notna().sum()
    print(f"  -> {out_path} ({len(df)} frame, {detected} frame terdeteksi pose)")
    return out_path
```

**Kode:** [extract_landmarks.py:154-180](../../client_pipeline/scripts/extract_landmarks.py#L154-L180)

```python
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+")
    parser.add_argument("--out-dir", default=str(DEFAULT_OUT_DIR))
    parser.add_argument("--min-detection-confidence", type=float, default=0.5)
    parser.add_argument("--min-tracking-confidence", type=float, default=0.5)
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--yolo-confidence", type=float, default=0.7)
    parser.add_argument("--crop-padding", type=float, default=0.75)
    args = parser.parse_args()

    videos = find_videos(args.inputs)
    if not videos:   
        print("Tidak ada video ditemukan.")
        return

    results = []
    for video_path in videos:
        out_path = process_video(
            video_path, args.out_dir,
            args.min_detection_confidence, args.min_tracking_confidence,
            force=args.force, yolo_confidence=args.yolo_confidence, crop_padding=args.crop_padding,
        )
        if out_path is not None:
            results.append(out_path)

    print(f"\nSelesai: {len(results)}/{len(videos)} video berhasil diekstrak.")
```


**filename_parser.py dan io_utils.py: membaca keterangan dari nama berkas, membuka video, menulis CSV**

**Kode:** [filename_parser.py:5-57](../../src/extraction/filename_parser.py#L5-L57)

```python
CAMERA_ANGLES = {"left45", "right45", "front"}

POSTURE_CLASSES_BY_EXERCISE = {
    "squat": {"correct", "kneeinward", "backbend"},
    "deadlift": {"correct", "backround", "armsspread"},
    "benchpress": {"correct", "headbacklift", "armsspread"},
}

_FILENAME_RE = re.compile(
    r"^(?P<exercise>[a-z]+)_(?P<posture_class>[a-z]+)_p(?P<participant_id>\d+)_"
    r"(?P<camera_angle>left45|right45|front)_take(?P<take>\d+)\.mp4$",
    re.IGNORECASE,
)


class FilenameParseError(ValueError):
    pass


def parse_video_filename(path):
    """Ubah nama berkas video jadi keterangan (latihan, postur, partisipan, sudut kamera, take); error bila tidak sesuai pola."""
    name = Path(path).name
    match = _FILENAME_RE.match(name)
    if not match:
        raise FilenameParseError(
            f"'{name}' tidak cocok pola {{exercise}}_{{posture_class}}_p{{id}}_"
            f"{{camera_angle}}_take{{NN}}.mp4"
        )

    exercise = match.group("exercise").lower()
    posture_class = match.group("posture_class").lower()
    camera_angle = match.group("camera_angle").lower()

    if exercise not in POSTURE_CLASSES_BY_EXERCISE:
        raise FilenameParseError(
            f"'{name}': exercise '{exercise}' tidak dikenal "
            f"(harus salah satu dari {sorted(POSTURE_CLASSES_BY_EXERCISE)})"
        )
    valid_postures = POSTURE_CLASSES_BY_EXERCISE[exercise]
    if posture_class not in valid_postures:
        raise FilenameParseError(
            f"'{name}': posture_class '{posture_class}' tidak dikenal untuk "
            f"exercise '{exercise}' (harus salah satu dari {sorted(valid_postures)})"
        )

    return {
        "exercise": exercise,
        "posture_class": posture_class,
        "participant_id": int(match.group("participant_id")),
        "camera_angle": camera_angle,
        "take": int(match.group("take")),
        "source_video": name,
    }
```

**Kode:** [io_utils.py:9-29](../../src/io_utils.py#L9-L29)

```python
def open_video_capture(source):
    """Buka video dan putar otomatis sesuai tag rotasi (video HP sering tersimpan miring)."""
    cap = cv2.VideoCapture(source)
    cap.set(cv2.CAP_PROP_ORIENTATION_AUTO, 1)
    return cap


def atomic_write_csv(df, path):
    """Simpan DataFrame ke CSV lewat berkas sementara supaya tidak rusak bila berkas sedang terbuka."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(
        dir=str(path.parent), prefix=f".{path.stem}.", suffix=".tmp.csv"
    )
    os.close(fd)
    try:
        df.to_csv(tmp_path, index=False)
        os.replace(tmp_path, path)
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
```


**joint_angles.py: nama 33 landmark**

**Kode:** [joint_angles.py:5-15](../../src/features/joint_angles.py#L5-L15)

```python
POSE_LANDMARK_NAMES = [
    "nose", "left_eye_inner", "left_eye", "left_eye_outer",
    "right_eye_inner", "right_eye", "right_eye_outer",
    "left_ear", "right_ear", "mouth_left", "mouth_right",
    "left_shoulder", "right_shoulder", "left_elbow", "right_elbow",
    "left_wrist", "right_wrist", "left_pinky", "right_pinky",
    "left_index", "right_index", "left_thumb", "right_thumb",
    "left_hip", "right_hip", "left_knee", "right_knee",
    "left_ankle", "right_ankle", "left_heel", "right_heel",
    "left_foot_index", "right_foot_index",
]
```


#### A2 Pelabelan

**label_phase.py: penanganan tombol dan alur satu CSV**

**Kode:** [label_phase.py:216-276](../../src/extraction/label_phase.py#L216-L276)

```python
        if key in (ord("q"), 27):
            n_defaulted = 0
            for i in range(n_frames):
                if override[i] is None:
                    override[i] = EXCLUDED
                    n_defaulted += 1
            if n_defaulted:
                print(f"\n[AUTO-EXCLUDE] {n_defaulted}/{n_frames} frame belum sempat kamu putuskan "
                      f"manual (u/d/e) -- otomatis ditandai EXCLUDED. Video ini langsung lolos syarat "
                      f"0-sisa-'auto' (build_dataset.py akan pakai video ini). Kalau nanti mau melabel "
                      f"ulang bagian ini, resume & override manual seperti biasa.")
            print(f"\n[QUIT ] {fmt(idx)}")
            break
        elif key == ord(" "):
            playing = not playing
            if playing and not session_started:
                session_started = True
                if auto_trim_start and idx > 0:
                    n_trimmed = 0
                    for i in range(idx):
                        if override[i] is None:
                            override[i] = EXCLUDED
                            n_trimmed += 1
                    if n_trimmed:
                        print(f"\n[AUTO-TRIM] frame 0-{idx - 1} ({n_trimmed} frame) ditandai EXCLUDED "
                              f"(sebelum titik play pertama)")
            print(f"\n[{'PLAY ' if playing else 'PAUSE'}] {fmt(idx)}")
        elif key == ord("u"):
            active_override = CONCENTRIC
            override[idx] = CONCENTRIC
            print(f"\n[OVERRIDE] -> UP/konsentrik mulai {fmt(idx)}")
        elif key == ord("d"):
            active_override = ECCENTRIC
            override[idx] = ECCENTRIC
            print(f"\n[OVERRIDE] -> DOWN/eksentrik mulai {fmt(idx)}")
        elif key == ord("e"):
            active_override = EXCLUDED
            override[idx] = EXCLUDED
            print(f"\n[OVERRIDE] -> EXCLUDED mulai {fmt(idx)}")
        elif key == ord("r"):
            active_override = None
            override[idx] = None
            print(f"\n[AUTO ] kembali ikut auto-detect mulai {fmt(idx)}")
        elif key == ord(","):
            playing = False
            idx = max(0, idx - 1)
            print(f"\n[STEP<] {fmt(idx)}")
        elif key == ord("."):
            playing = False
            idx = min(n_frames - 1, idx + 1)
            print(f"\n[STEP>] {fmt(idx)}")
        elif key == ord("["):
            speed = max(0.1, round(speed - 0.25, 2))
            print(f"\n[SPEED] {speed:.2f}x")
        elif key == ord("]"):
            speed = min(4.0, round(speed + 0.25, 2))
            print(f"\n[SPEED] {speed:.2f}x")
        elif key == ord("s"):
            merged = _merge(phase_auto, override)
            _save_labeled_csv(df, merged, override, meta)
            print(f"[SAVED] {_phase_summary(merged, override)}")
```

**Kode:** [label_phase.py:326-396](../../src/extraction/label_phase.py#L326-L396)

```python
def label_one_csv(csv_path, args):
    """Jalankan pelabelan satu CSV; True bila berhasil."""
    csv_path = Path(csv_path)
    df = pd.read_csv(csv_path)
    if df.empty:
        print("[error] CSV kosong.")
        return False

    exercise = df["exercise"].iloc[0]
    if exercise not in PRIMARY_ANGLE_BASE_BY_EXERCISE:
        print(f"[error] exercise '{exercise}' tidak dikenal.")
        return False

    meta = {
        "exercise": exercise,
        "posture_class": df["posture_class"].iloc[0],
        "source_video": df["source_video"].iloc[0],
        "csv_path": csv_path,
    }
    fps = float(df["fps"].iloc[0]) if "fps" in df.columns else 30.0

    primary, phase_auto, smoothed = compute_auto_phase(
        df, exercise, args.smooth_window, fps,
        min_prominence_deg=args.min_peak_prominence,
        min_distance_sec=args.min_peak_distance_sec,
    )
    rep_estimate = estimate_rep_count(
        smoothed, fps,
        min_prominence_deg=args.min_peak_prominence,
        min_distance_sec=args.min_peak_distance_sec,
    )
    n_missing = primary.isna().sum()

    print(f"[file] {csv_path.name}  ({len(df)} frame @ {fps:.2f} fps = {len(df) / fps:.1f} detik)")
    print(f"[auto] exercise={exercise}  posture_class={meta['posture_class']}  "
          f"primary_angle={PRIMARY_ANGLE_BASE_BY_EXERCISE[exercise]}  "
          f"visibility_threshold={VISIBILITY_THRESHOLD}")
    print(f"[auto] estimasi repetisi (draft, QA saja): {rep_estimate}")
    if n_missing:
        print(f"[warn] {n_missing}/{len(df)} frame primary_angle NaN (occluded/tidak terdeteksi)")

    override = np.array([None] * len(df), dtype=object)

    # lanjutkan label manual dari sesi sebelumnya
    if "phase" in df.columns and "label_source" in df.columns:
        prev_manual_mask = (df["label_source"] == "manual").to_numpy()
        n_resumed = int(prev_manual_mask.sum())
        if n_resumed:
            prev_phase = df["phase"].to_numpy()
            for i in np.flatnonzero(prev_manual_mask):
                override[i] = prev_phase[i]
            print(f"[resume] {n_resumed}/{len(df)} frame manual dari sesi sebelumnya dimuat balik "
                  f"sebagai override awal (tidak akan hilang kalau kamu tidak sentuh ulang).")

    override = apply_time_trim(override, fps, len(df), args.start_sec, args.end_sec)

    if not args.auto_only:
        video_path = find_source_video(exercise, meta["source_video"])
        if video_path is None:
            print(f"[warn] video sumber tidak ditemukan di data/raw_videos/{exercise}/"
                  f"{meta['source_video']} -- lewati review interaktif, simpan draft auto.")
        else:
            phase_auto, override = run_interactive_review(
                video_path, df, phase_auto, primary, meta, fps, override, args.speed,
                auto_trim_start=not args.no_auto_trim_start,
            )

    final_phase = _merge(phase_auto, override)
    _save_labeled_csv(df, final_phase, override, meta)
    print(f"[hasil] {_phase_summary(final_phase, override)}")
    return True
```


**skeleton_draw.py: titik ke piksel dan menggambar kerangka**

**Kode:** [skeleton_draw.py:41-73](../../src/features/skeleton_draw.py#L41-L73)

```python
def landmark_pixel_points(row, w, h, min_visibility=DEFAULT_MIN_DRAW_VISIBILITY):
    """dict {landmark_index: (px, py)} untuk titik yang cukup visible."""
    points = {}
    for name in POSE_LANDMARK_NAMES:
        x = pd.to_numeric(row.get(f"{name}_x"), errors="coerce")
        y = pd.to_numeric(row.get(f"{name}_y"), errors="coerce")
        v = pd.to_numeric(row.get(f"{name}_v"), errors="coerce")
        if pd.notna(x) and pd.notna(y) and pd.notna(v) and v >= min_visibility:
            points[NAME_TO_INDEX[name]] = (int(x * w), int(y * h))
    return points


def draw_skeleton(frame, row, color=(60, 200, 60), min_visibility=DEFAULT_MIN_DRAW_VISIBILITY,
                   connections=BODY_CONNECTIONS):
    """Gambar skeleton dari 1 baris landmark CSV langsung ke `frame` (in-place).

    Default `connections=BODY_CONNECTIONS` -- badan saja, gaya Ko et al.
    Pakai `connections=FULL_MP_CONNECTIONS` utk tampilan 33 titik lengkap.

    Returns jumlah titik badan yang berhasil digambar (0 = orang tidak
    terdeteksi/occluded total di frame ini)."""
    h, w = frame.shape[:2]
    all_points = landmark_pixel_points(row, w, h, min_visibility)
    body_indices = {i for pair in connections for i in pair}
    points = {i: pt for i, pt in all_points.items() if i in body_indices}

    for a_idx, b_idx in connections:
        if a_idx in points and b_idx in points:
            cv2.line(frame, points[a_idx], points[b_idx], color, 2)
    for pt in points.values():
        cv2.circle(frame, pt, 3, color, -1)

    return len(points)
```


#### A3 Sudut

**joint_angles.py: daftar tiga titik, sudut frame, sudut utama**

**Kode:** [joint_angles.py:20-38](../../src/features/joint_angles.py#L20-L38)

```python
JOINT_ANGLE_TRIPLES = {
    "left_elbow_angle": ("left_shoulder", "left_elbow", "left_wrist"),
    "right_elbow_angle": ("right_shoulder", "right_elbow", "right_wrist"),
    "left_shoulder_angle": ("left_elbow", "left_shoulder", "left_hip"),
    "right_shoulder_angle": ("right_elbow", "right_shoulder", "right_hip"),
    "left_hip_angle": ("left_shoulder", "left_hip", "left_knee"),
    "right_hip_angle": ("right_shoulder", "right_hip", "right_knee"),
    "left_knee_angle": ("left_hip", "left_knee", "left_ankle"),
    "right_knee_angle": ("right_hip", "right_knee", "right_ankle"),
    "left_ankle_angle": ("left_knee", "left_ankle", "left_heel"),
    "right_ankle_angle": ("right_knee", "right_ankle", "right_heel"),
}
# sudut leher: rata-rata dua tiga-titik (kiri dan kanan)
NECK_ANGLE_TRIPLES = (
    ("left_shoulder", "nose", "left_hip"),
    ("right_shoulder", "nose", "right_hip"),
)

ANGLE_COLUMNS = ["neck_angle"] + list(JOINT_ANGLE_TRIPLES.keys())
```

**Kode:** [joint_angles.py:145-175](../../src/features/joint_angles.py#L145-L175)

```python
def compute_frame_angles(row, visibility_threshold=VISIBILITY_THRESHOLD, use_z=False):
    """11 sudut satu frame dan penanda usable (minimal satu sudut terisi)."""
    # usable bila minimal satu sudut terisi
    angles = compute_joint_angles(row, visibility_threshold, use_z)
    has_data = not all(np.isnan(v) for v in angles.values())
    return angles, bool(has_data)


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


**sliding_window.py: sudut dan koordinat per frame**

**Kode:** [sliding_window.py:14-30](../../src/features/sliding_window.py#L14-L30)

```python
def compute_frame_features(df, visibility_threshold=VISIBILITY_THRESHOLD, use_z=False):
    """Per frame: hitung 11 sudut dan penanda usable, lalu salin 33 landmark (x, y, z, visibility)."""
    angle_rows = []
    usable_flags = []
    # tiap frame: 11 sudut dan penanda usable
    for _, row in df.iterrows():
        angles, usable = compute_frame_angles(row, visibility_threshold, use_z)
        angle_rows.append(angles)
        usable_flags.append(usable)

    angles_df = pd.DataFrame(angle_rows, index=df.index)[ANGLE_COLUMNS]
    angles_df["usable"] = usable_flags
    # salin koordinat mentah 33 landmark
    for name in POSE_LANDMARK_NAMES:
        for axis in ("x", "y", "z", "v"):
            angles_df[f"{name}_{axis}"] = df[f"{name}_{axis}"].to_numpy()
    return angles_df
```


#### A4 Run dan pembagian

**build_dataset.py: memilih video berlabel, membaca run, langkah 1 dan 2 pada main()**

**Kode:** [build_dataset.py:35-59](../../src/features/build_dataset.py#L35-L59)

```python
def find_labeled_videos(exercise):
    """Pilih CSV yang semua framenya berlabel manual (kolom label_source tanpa 'auto')."""
    exercise_dir = EXTRACTED_DIR / exercise
    if not exercise_dir.exists():
        return [], []
    ready, skipped = [], []
    for p in sorted(exercise_dir.rglob("*.csv")):
        df = pd.read_csv(p, usecols=lambda c: c in ("label_source",))
        if "label_source" not in df.columns:
            skipped.append((p, "belum dilabel sama sekali"))
            continue
        n_auto = (df["label_source"] == "auto").sum()
        if n_auto > 0:
            skipped.append((p, f"masih ada {n_auto} frame 'auto' (belum 100% manual)"))
            continue
        ready.append(p)
    return ready, skipped


def load_video_runs(csv_path, visibility_threshold, use_z=False):
    """Baca CSV satu video: hitung sudut per frame lalu cari run."""
    df = pd.read_csv(csv_path).reset_index(drop=True)
    feat_df = compute_frame_features(df, visibility_threshold, use_z)
    runs = find_valid_runs(df, feat_df)
    return df, feat_df, runs
```

**Kode:** [build_dataset.py:179-211](../../src/features/build_dataset.py#L179-L211)

```python
    # langkah 1: sudut per frame dan run untuk semua video
    videos = []  # data tiap video
    pool_by_class = {}  # kelas -> daftar run beserta panjangnya
    for vi, p in enumerate(ready):
        df, feat_df, runs = load_video_runs(p, args.visibility_threshold, args.use_z)
        videos.append({"path": p, "df": df, "feat_df": feat_df})
        groups = group_fragmented_runs(df, runs, args.max_fragment_gap)
        for group in groups:
            cls = df["class"].iloc[group[0][0]]
            length = sum(r[1] - r[0] for r in group)
            pool_by_class.setdefault(cls, []).append(((vi, tuple(group)), length))
        n_merged = len(runs) - len(groups)
        merged_note = f", {n_merged} run digabung (gap pendek) jadi {len(groups)} unit alokasi" if n_merged else ""
        print(f"[baca] {p.name}: {len(runs)} run/repetisi ditemukan{merged_note}")

    # langkah 2: bagi run ke train dan test per kelas (target 70:30)
    per_video_train_runs = {vi: [] for vi in range(len(videos))}
    per_video_test_runs = {vi: [] for vi in range(len(videos))}
    print(f"\n=== Alokasi run per kelas (global, target train:test = "
          f"{(1 - args.test_size) * 100:.0f}:{args.test_size * 100:.0f}) ===")
    for cls, items in sorted(pool_by_class.items()):
        assignment = allocate_runs_balanced(items, args.test_size, rng)
        n_train = sum(1 for v in assignment.values() if v == "train")
        n_test = sum(1 for v in assignment.values() if v == "test")
        frames_train = sum(length for (key, length) in items if assignment.get(key) == "train")
        frames_test = sum(length for (key, length) in items if assignment.get(key) == "test")
        total_frames = frames_train + frames_test
        pct = frames_test / total_frames * 100 if total_frames else 0
        print(f"  {cls}: {n_train} run train + {n_test} run test "
              f"({frames_train} + {frames_test} frame, test={pct:.1f}%)")
        for (vi, group), length in items:
            target = per_video_train_runs[vi] if assignment[(vi, group)] == "train" else per_video_test_runs[vi]
            target.extend(group)  # satu grup selalu ke sisi yang sama
```


#### A5 Normalisasi

**window_scaler.py (seluruh kelas) dan langkah 3 serta penyimpanan scaler pada build_dataset.py**

**Kode:** [window_scaler.py:12-66](../../src/features/window_scaler.py#L12-L66)

```python
class WindowFeatureScaler:
    def __init__(self):
        self.angle_min_ = {}  # nama sudut -> nilai minimum
        self.angle_max_ = {}
        self.angle_cols_by_base_ = {}  # nama sudut -> kolom window _f0.._fN

    # dipakai saat pelatihan: per frame, sebelum window dibentuk
    def fit_frame(self, frame_df, columns=ANGLE_COLUMNS):
        """Catat sudut terkecil dan terbesar dari frame latih saja."""
        for col in columns:
            if col not in frame_df.columns:
                continue
            values = frame_df[col].to_numpy(dtype=float)
            self.angle_min_[col] = float(np.nanmin(values))
            self.angle_max_[col] = float(np.nanmax(values))
        return self

    def transform_frame(self, frame_df, columns=ANGLE_COLUMNS):
        """Ubah sudut tiap frame ke skala 0 sampai 1 (Persamaan 5), untuk data latih dan uji sebelum window dibentuk."""
        frame_df = frame_df.copy()
        for col in columns:
            if col not in self.angle_min_ or col not in frame_df.columns:
                continue
            lo, hi = self.angle_min_[col], self.angle_max_[col]
            span = hi - lo
            # Persamaan 5: (nilai - min) / (max - min)
            frame_df[col] = 0.0 if span == 0 else (frame_df[col] - lo) / span
        return frame_df

    # daftar kolom sudut pada window
    def configure_columns(self, window_columns):
        angle_cols_by_base = {}
        for c in window_columns:
            m = _FRAME_COL_RE.match(c)
            if m and m.group(1) in ANGLE_COLUMNS:
                angle_cols_by_base.setdefault(m.group(1), []).append(c)
        for cols in angle_cols_by_base.values():
            cols.sort(key=lambda c: int(c.rsplit("_f", 1)[1]))
        self.angle_cols_by_base_ = angle_cols_by_base
        return self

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

**Kode:** [build_dataset.py:213-226](../../src/features/build_dataset.py#L213-L226)

```python
    # langkah 3: normalisasi Min-Max sudut (Persamaan 5), min dan max dari frame latih
    scaler = WindowFeatureScaler()
    train_frame_chunks = []
    for vi, v in enumerate(videos):
        for run_start, run_end in per_video_train_runs[vi]:
            train_frame_chunks.append(v["feat_df"].iloc[run_start:run_end][ANGLE_COLUMNS])
    train_frame_angles = (pd.concat(train_frame_chunks, ignore_index=True)
                           if train_frame_chunks else pd.DataFrame(columns=ANGLE_COLUMNS))
    scaler.fit_frame(train_frame_angles)
    for v in videos:
        v["feat_df"] = scaler.transform_frame(v["feat_df"])
    print(f"\n[ok] {len(ANGLE_COLUMNS)} kolom angle dinormalisasi di level frame "
          f"(dari {len(train_frame_angles)} frame train), sebelum window dibentuk "
          f"(koordinat tidak dinormalisasi)")
```

**Kode:** [build_dataset.py:299-318](../../src/features/build_dataset.py#L299-L318)

```python
    # simpan daftar kolom window di scaler (dipakai saat live)
    train_df = train_df.copy()
    test_df = test_df.copy()
    scaler.configure_columns(feat_cols)

    SPLITS_DIR.mkdir(parents=True, exist_ok=True)
    train_path = SPLITS_DIR / f"{tag}_train.csv"
    test_path = SPLITS_DIR / f"{tag}_test.csv"
    # simpan tabel train dan test (satu baris = satu window)
    atomic_write_csv(train_df[META_COLUMNS + feat_cols], train_path)
    atomic_write_csv(test_df[META_COLUMNS + feat_cols], test_path)

    print(f"\n[ok] disimpan: {train_path}")
    print(f"[ok] disimpan: {test_path}")

    # simpan scaler dan konfigurasi fitur
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    scaler_path = MODELS_DIR / f"{tag}_scaler.pkl"
    with open(scaler_path, "wb") as f:
        pickle.dump(scaler, f)
```


#### A6 Sliding window

**sliding_window.py: seluruh pembentuk window**

**Kode:** [sliding_window.py:80-149](../../src/features/sliding_window.py#L80-L149)

```python
def build_windows_from_runs(df, feat_df, runs, window_sec, stride=1, split_label=None, coord_mode="mean",
                             coord_relative=False):
    """Bangun window dari run: 165 fitur sudut, 132 rata-rata koordinat, 66 koordinat relatif (363 fitur)."""
    fps = float(df["fps"].iloc[0]) if "fps" in df.columns else 30.0
    # Persamaan 2: panjang window (frame)
    swl = max(1, round(fps * window_sec))

    meta_cols = ["exercise", "posture_class", "participant_id", "camera_angle", "take", "source_video"]
    windows = []
    window_idx = 0
    n_dropped_nan = 0
    # satu run pada satu waktu; window tidak melewati batas run
    for run_start, run_end in runs:
        run_len = run_end - run_start
        if run_len < swl:
            continue
        swm = run_len - swl + 1  # Persamaan 3: jumlah window dalam satu run
        for w_start in range(run_start, run_start + swm, stride):
            w_end = w_start + swl  # batas akhir, tidak termasuk
            window_feat = feat_df.iloc[w_start:w_end]

            # 165 fitur: 11 sudut x 15 frame, urut waktu
            angle_block = {}
            for f in range(swl):
                for col in ANGLE_COLUMNS:
                    angle_block[f"{col}_f{f}"] = window_feat[col].iloc[f]

            # 132 fitur: rata-rata x, y, z, visibility dari 33 landmark
            coord_block = {}
            for name in POSE_LANDMARK_NAMES:
                for axis in ("x", "y", "z", "v"):
                    col = f"{name}_{axis}"
                    if coord_mode == "mean":
                        coord_block[f"coord_mean_{col}"] = window_feat[col].mean()
                    else:
                        for f in range(swl):
                            coord_block[f"coord_{col}_f{f}"] = window_feat[col].iloc[f]
            # 66 fitur: koordinat relatif (Persamaan 6-9)
            if coord_relative:
                coord_block.update(compute_relative_coordinates(coord_block))

            # window yang masih memuat nilai kosong (NaN) dibuang
            if any(v != v for v in angle_block.values()) or any(v != v for v in coord_block.values()):
                n_dropped_nan += 1
                continue

            row = {c: df[c].iloc[w_start] for c in meta_cols}
            row["class"] = df["class"].iloc[w_start]
            row["phase"] = df["phase"].iloc[w_start]
            suffix = f"_{split_label}" if split_label else ""
            row["window_id"] = f"{df['source_video'].iloc[w_start]}{suffix}_w{window_idx}"
            row["split"] = split_label if split_label else ""
            row["start_frame_idx"] = int(df["frame_idx"].iloc[w_start])
            row["end_frame_idx"] = int(df["frame_idx"].iloc[w_end - 1])
            row["start_timestamp_sec"] = float(df["timestamp_sec"].iloc[w_start])
            row["window_len_frames"] = swl
            row["fps"] = fps
            row.update(angle_block)
            row.update(coord_block)

            windows.append(row)
            window_idx += 1

    if n_dropped_nan:
        print(f"    [info] {n_dropped_nan} window dibuang (masih mengandung NaN -- "
              f"occlusion 1/lebih titik jatuh persis di window itu)")

    if not windows:
        return None
    return pd.DataFrame(windows)
```


**build_dataset.py: daftar kolom fitur dan langkah 4 (window per sisi)**

**Kode:** [build_dataset.py:113-131](../../src/features/build_dataset.py#L113-L131)

```python
def feature_columns(window_len_frames, coord_mode="mean", coord_relative=False):
    """Urutan nama kolom fitur (harus sama dengan yang dibentuk saat live)."""
    cols = []
    for f in range(window_len_frames):
        for col in ANGLE_COLUMNS:
            cols.append(f"{col}_f{f}")
    for name in POSE_LANDMARK_NAMES:
        for axis in ("x", "y", "z", "v"):
            col = f"{name}_{axis}"
            if coord_mode == "mean":
                cols.append(f"coord_mean_{col}")
            else:
                for f in range(window_len_frames):
                    cols.append(f"coord_{col}_f{f}")
    if coord_relative:
        for name in POSE_LANDMARK_NAMES:
            cols.append(f"coord_rel_{name}_x")
            cols.append(f"coord_rel_{name}_y")
    return cols
```

**Kode:** [build_dataset.py:228-251](../../src/features/build_dataset.py#L228-L251)

```python
    # langkah 4: bangun window dari run milik tiap sisi
    train_parts, test_parts = [], []
    for vi, v in enumerate(videos):
        train_w = build_windows_from_runs(
            v["df"], v["feat_df"], per_video_train_runs[vi], args.window_sec, args.stride,
            split_label="train", coord_mode=args.coord_mode, coord_relative=args.coord_relative)
        test_w = build_windows_from_runs(
            v["df"], v["feat_df"], per_video_test_runs[vi], args.window_sec, args.stride,
            split_label="test", coord_mode=args.coord_mode, coord_relative=args.coord_relative)
        n_train = len(train_w) if train_w is not None else 0
        n_test = len(test_w) if test_w is not None else 0
        print(f"[ok] {v['path'].name}: {n_train} window train + {n_test} window test")

        parts = [w for w in (train_w, test_w) if w is not None]
        if not parts:
            print(f"[warn] {v['path'].name}: 0 window dihasilkan sama sekali (durasi run < window_sec)")
            continue
        combined_video = pd.concat(parts, ignore_index=True)
        out_path = out_dir / f"{v['path'].stem}_windowed.csv"
        atomic_write_csv(combined_video, out_path)
        if train_w is not None:
            train_parts.append(train_w)
        if test_w is not None:
            test_parts.append(test_w)
```


#### A7 Relatif dan flip

**joint_angles.py: pasangan kiri-kanan; build_dataset.py: langkah flip**

**Kode:** [joint_angles.py:40-56](../../src/features/joint_angles.py#L40-L56)

```python
# pasangan landmark kiri-kanan untuk flip
LEFT_RIGHT_LANDMARK_PAIRS = []
_seen_lr = set()
for _name in POSE_LANDMARK_NAMES:
    if _name in _seen_lr:
        continue
    if _name.startswith("left_"):
        _pair = "right_" + _name[len("left_"):]
    elif _name.endswith("_left"):
        _pair = _name[: -len("_left")] + "_right"
    else:
        continue
    if _pair in POSE_LANDMARK_NAMES:
        LEFT_RIGHT_LANDMARK_PAIRS.append((_name, _pair))
        _seen_lr.update((_name, _pair))

LEFT_RIGHT_ANGLE_PAIRS = [(c, c.replace("left_", "right_", 1)) for c in ANGLE_COLUMNS if c.startswith("left_")]
```

**Kode:** [build_dataset.py:282-288](../../src/features/build_dataset.py#L282-L288)

```python
    # langkah 5: flip horizontal, hanya data latih (Persamaan 10)
    if args.flip_augment:
        from src.features.augmentation import flip_horizontal
        flipped = flip_horizontal(train_df)
        flipped["window_id"] = flipped["window_id"] + "_flip"
        train_df = pd.concat([train_df, flipped], ignore_index=True)
        print(f"\n[ok] flip-augment: train digandakan jadi {len(train_df)} window")
```


#### A8 Random Forest

**train_model.py: membaca tabel, menyimpan evaluasi, gambar confusion matrix**

**Kode:** [train_model.py:33-43](../../src/training/train_model.py#L33-L43)

```python
def load_split(exercise, split_name):
    path = SPLITS_DIR / f"{exercise}_{split_name}.csv"
    if not path.exists():
        raise FileNotFoundError(
            f"{path} tidak ada -- jalankan dulu: python src/features/build_dataset.py {exercise}"
        )
    df = pd.read_csv(path)
    feat_cols = [c for c in df.columns if c not in META_COLUMNS]
    X = df[feat_cols]
    y = df["class"]
    return X, y, feat_cols
```

**Kode:** [train_model.py:46-63](../../src/training/train_model.py#L46-L63)

```python
def plot_confusion_matrix(cm, labels, out_path, title):
    fig, ax = plt.subplots(figsize=(1.1 * len(labels) + 2, 1.1 * len(labels) + 2))
    im = ax.imshow(cm, cmap="Blues")
    ax.set_xticks(range(len(labels)))
    ax.set_yticks(range(len(labels)))
    ax.set_xticklabels(labels, rotation=45, ha="right", fontsize=8)
    ax.set_yticklabels(labels, fontsize=8)
    ax.set_xlabel("Prediksi")
    ax.set_ylabel("Aktual (ground truth)")
    ax.set_title(title)
    for i in range(len(labels)):
        for j in range(len(labels)):
            ax.text(j, i, str(cm[i, j]), ha="center", va="center",
                     color="white" if cm[i, j] > cm.max() / 2 else "black", fontsize=8)
    fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    fig.tight_layout()
    fig.savefig(out_path, dpi=130)
    plt.close(fig)
```

**Kode:** [train_model.py:140-162](../../src/training/train_model.py#L140-L162)

```python
    eval_path = MODELS_DIR / f"{args.exercise}_evaluation.json"
    eval_result = {
        "exercise": args.exercise,
        "n_train": len(X_train),
        "n_test": len(X_test),
        "n_features": len(feat_cols),
        "classes": labels,
        "accuracy": accuracy,
        "precision_weighted": precision,
        "recall_weighted": recall,
        "f1_weighted": f1,
        "classification_report": report,
        "confusion_matrix": cm.tolist(),
        "hyperparameters": {"n_estimators": args.n_estimators, "min_samples_leaf": args.min_samples_leaf,
                             "class_weight": "balanced", "random_state": args.random_state},
    }
    with open(eval_path, "w") as f:
        json.dump(eval_result, f, indent=2)
    print(f"[ok] hasil evaluasi disimpan: {eval_path}")

    cm_path = MODELS_DIR / f"{args.exercise}_confusion_matrix.png"
    plot_confusion_matrix(cm, labels, cm_path, f"Confusion Matrix -- {args.exercise} (RF)")
    print(f"[ok] confusion matrix disimpan: {cm_path}")
```
