# Skripsi: Aplikasi Web Pemantau Postur Beban Bebas (YOLOv11 + MediaPipe)

Timothy Jonathan David Teguh (C14230133) — Informatika, Universitas Kristen Petra
Mitra: Derich Fitness Gym

Aplikasi web yang menilai postur squat, bench press, dan deadlift dari video atau
kamera, menghitung repetisi, lalu memberi peringatan teks + suara kalau postur salah.

Sistem utama (yang dibahas di buku) ada di folder `client_pipeline/`.
Repo referensi Ko et al. (2024) hanya dipelajari, tidak dikopi.
Berkas ini adalah satu-satunya README proyek.

## Peta folder

- `data/raw_videos/` — video mentah (`{squat,benchpress,deadlift}/pN/{postur}/`) dan `testing/` untuk video uji
- `client_pipeline/` — **sistem utama**
  - `scripts/` — `extract_landmarks.py`, `migrate_labels.py`, `build_dataset.py`, `train_model.py`
  - `data/extracted_landmarks/` — hasil ekstraksi pose (CSV)
  - `data/labeled/` — CSV yang sudah dilabel fase (dipakai untuk bikin dataset)
  - `data/windowed_features/` — dataset hasil sliding window (train dan test)
  - `models/` — model hasil training (`*_rf.pkl`), `*_feature_config.json`, `*_evaluation.json`
  - `webapp/app.py` — server (halaman web + WebSocket, satu port)
  - `webapp/frontend/` — `index.html`, `yolo.js`, `crop.js`, model YOLO dan MediaPipe untuk browser
  - `webapp/backend/landmark_pipeline.py` — otak di server: sudut, window, klasifikasi, hitung repetisi
- `client_pipeline_v2/` — model v2 (231 fitur) sebagai pembanding untuk pengujian E2 v2
- `src/` — kode yang dipakai bareng: `extraction/`, `features/`, `training/`, `detection/`, `app/` (hanya `rep_counter.py` dan `warnings_content.py` yang dipakai)
- `models/yolo11n.pt` — model YOLO untuk ekstraksi (dipakai script ekstraksi, jangan dihapus)
- `docs/` — buku, proposal, referensi, dan `pengujian/` (skrip dan hasil Bab IV)

## Kenapa ada folder yang mirip?

| Yang terlihat mirip | Yang dipakai | Penjelasan |
|---|---|---|
| `client_pipeline/models/`, `client_pipeline_v2/models/`, `models/` | `client_pipeline/models/` | Itu model utama (v1) yang dipakai aplikasi dan dibahas di buku. `client_pipeline_v2/models/` adalah model pembanding v2 untuk E2 v2 (tanpa 132 koordinat absolut, jadi 231 fitur). `models/` di akar hanya dipakai untuk `yolo11n.pt`; model lain di dalamnya sisa versi pertama dan tidak dipakai. |
| `data/extracted_landmarks/` (akar), `client_pipeline/data/extracted_landmarks/`, `client_pipeline/data/labeled/` | `client_pipeline/data/labeled/` | Ekstraksi pertama (akar) memakai MediaPipe versi lama dan di situlah label manual dibuat. Browser hanya punya MediaPipe Tasks, jadi data diekstrak ulang dengan Tasks dan crop YOLO (`client_pipeline/data/extracted_landmarks/`). `labeled/` adalah hasil ekstraksi baru plus label. |
| Apakah label dibuat ulang? | Tidak | `migrate_labels.py` menyalin label per nomor frame ke data baru. Hasilnya 81 dari 81 video identik dengan label lama. |
| `extract_landmarks.py` ada di dua tempat | `client_pipeline/scripts/` | Yang di `src/extraction/` adalah versi pertama; sekarang hanya dipakai `migrate_labels.py` untuk fungsi bantu. |
| `src/` dan `client_pipeline/` | Keduanya | `src/` berisi kode bersama (fitur, deteksi, pelatihan, repetisi). `client_pipeline/` berisi perintah yang dijalankan, aplikasi web, model, dan data. |
| `app.py` di akar dan `src/app/live_pipeline.py` | Tidak dipakai | Versi pertama (Streamlit). Sistem di buku adalah `client_pipeline/webapp/`. |
| `data/windowed_features/` (akar) | `client_pipeline/data/windowed_features/` | Dataset akhir: train 39.298 window (setelah flip) dan test 7.432 window. |

## Cara kerja singkat

**Offline (training):**
video mentah -> ekstrak pose (YOLO crop + MediaPipe Tasks, 33 titik) -> label fase naik/turun ->
hitung 11 sudut sendi -> bagi train/test (target 70:30) -> normalisasi Min-Max pada sudut
(dihitung dari data train) -> sliding window 0,5 detik (15 frame) -> koordinat relatif ->
flip horizontal (khusus data train) -> latih Random Forest (1 model per latihan).

**Live (web):**
- Browser: YOLO11n cari orang -> crop -> MediaPipe ambil 33 titik -> titik dikirim ke server lewat WebSocket.
- Server: hitung sudut -> kumpulkan 15 frame -> koordinat relatif -> Random Forest klasifikasi ->
  hitung repetisi -> nilai tiap siklus -> kirim hasil balik ke browser.

## Setelan produksi

Nilai default di script **tidak sama** dengan nilai produksi. Tanpa flag di bawah, model yang
keluar bukan model yang dipakai aplikasi.

| Setelan | Nilai | Ditetapkan di mana |
|---|---|---|
| Panjang window | 0,5 detik (15 frame) | `build_dataset.py --window-sec 0.5` (default script 1.0) |
| Koordinat relatif | aktif | `build_dataset.py --coord-relative` |
| Flip horizontal | aktif (train saja) | `build_dataset.py --flip-augment` |
| `min_samples_leaf` Random Forest | 4 | `train_model.py --min-samples-leaf 4` (default script 1) |
| `n_estimators` | 100 | default script |
| `class_weight`, `random_state` | balanced, 42 | tertulis di kode |
| Batas visibility titik | 0,6 | default di `joint_angles.py` |

File `*_feature_config.json` dan `*_evaluation.json` di folder `models/` hanyalah catatan
nilai yang dipakai saat training. Nilai aslinya ditentukan lewat command di bawah.

## Command dari awal sampai akhir

Semua command dijalankan dari root folder project (`skripsi-postur-gym`), pakai PowerShell.

### 0. Persiapan (sekali saja)

```powershell
venv\Scripts\python.exe -m pip install -r requirements.txt
venv\Scripts\python.exe -m pip install websockets
```

`websockets` dipakai server web dan belum tercatat di `requirements.txt`.

### 1. Ekstrak pose dari video

```powershell
venv\Scripts\python.exe client_pipeline\scripts\extract_landmarks.py data\raw_videos\squat
venv\Scripts\python.exe client_pipeline\scripts\extract_landmarks.py data\raw_videos\benchpress
venv\Scripts\python.exe client_pipeline\scripts\extract_landmarks.py data\raw_videos\deadlift
```

Hasil masuk ke `client_pipeline\data\extracted_landmarks\`. CSV yang sudah ada
dilewati. Tambah `--force` kalau mau ekstrak ulang.
Nama file video harus mengikuti pola `{latihan}_{postur}_p{N}_{sudut}_take01.mp4`.

### 2. Label fase naik/turun (manual)

Untuk video P1-P3, label lama sudah digabung ke data baru. Tidak perlu diulang, kecuali habis ekstrak ulang:

```powershell
venv\Scripts\python.exe client_pipeline\scripts\migrate_labels.py data\raw_videos\squat data\raw_videos\benchpress data\raw_videos\deadlift
```

Untuk video baru, label manual pakai satu CSV atau satu folder:

```powershell
venv\Scripts\python.exe src\extraction\label_phase.py client_pipeline\data\extracted_landmarks\squat\p4\correct\squat_correct_p4_left45_take01.csv
venv\Scripts\python.exe src\extraction\label_batch.py client_pipeline\data\extracted_landmarks\squat\p4\correct
```

Kontrol saat playback: `space` play/pause (pertama kali = tandai mulai gerakan), `u`/`d` tandai
naik/turun, `e` buang, `r` ikut auto, `,` `.` mundur/maju 1 frame, `s` simpan, `q` simpan lalu keluar.

Alat ini hanya melabel fase. Postur (benar atau salah) dan sudut kamera diambil dari nama berkas video.
Hasilnya kolom `phase`, `label_source` (manual atau auto), dan `class` (latihan_postur_fase).
Dataset hanya memakai CSV yang semua framenya berlabel manual.

Setelah semua CSV di folder itu selesai dilabel, salin ke folder `labeled` (struktur folder sama):

```powershell
Copy-Item client_pipeline\data\extracted_landmarks\squat\p4 -Destination client_pipeline\data\labeled\squat\p4 -Recurse
```

### 3. Bikin dataset

```powershell
venv\Scripts\python.exe client_pipeline\scripts\build_dataset.py squat --window-sec 0.5 --coord-relative --flip-augment
venv\Scripts\python.exe client_pipeline\scripts\build_dataset.py benchpress --window-sec 0.5 --coord-relative --flip-augment
venv\Scripts\python.exe client_pipeline\scripts\build_dataset.py deadlift --window-sec 0.5 --coord-relative --flip-augment
```

Hasil: `client_pipeline\data\windowed_features\splits\{latihan}_train.csv` dan `{latihan}_test.csv`
(satu baris = satu window: 15 kolom keterangan + 363 fitur), serta `{latihan}_scaler.pkl` dan
`{latihan}_feature_config.json` di `client_pipeline\models\`.

### 4. Latih model

```powershell
venv\Scripts\python.exe client_pipeline\scripts\train_model.py squat --min-samples-leaf 4
venv\Scripts\python.exe client_pipeline\scripts\train_model.py benchpress --min-samples-leaf 4
venv\Scripts\python.exe client_pipeline\scripts\train_model.py deadlift --min-samples-leaf 4
```

Hasil di `client_pipeline\models\`: `*_rf.pkl`, `*_evaluation.json`, `*_confusion_matrix.png`.
Tiap kali training, jalankan `build_dataset.py` dulu. Training menghapus file scaler sementara,
jadi kalau dijalankan dua kali berturut-turut tanpa build ulang akan error.

### 5. Jalankan aplikasi web

```powershell
venv\Scripts\python.exe client_pipeline\webapp\app.py
```

Lalu buka browser ke http://localhost:8600

Model dibaca ulang setiap klik "Mulai Analisis", jadi setelah training ulang server tidak perlu
dimatikan. Stop server dengan `Ctrl+C`.

### 6. Akses dari luar jaringan (misalnya HP)

Buka terminal KEDUA, biarkan terminal langkah 5 tetap jalan:

```powershell
.\cloudflared.exe tunnel --url http://localhost:8600
```

Akan muncul link `https://xxxx.trycloudflare.com`. Link berubah tiap kali dijalankan ulang, dan mati
kalau salah satu terminal ditutup.

### 7. Tes pakai video

Di halaman web pilih mode "Upload Video", pilih latihan, pilih file (misalnya dari
`data\raw_videos\testing\`), lalu klik "Mulai Analisis". Hasil (jumlah repetisi dan kelas tiap siklus)
muncul di halaman setelah selesai.

## Kalau ada data baru (misalnya P4)

Urutannya: langkah 1 -> langkah 2 (label + salin ke `labeled`) -> langkah 3 -> langkah 4 -> langkah 5.
Angka jumlah sampel di laporan berubah kalau data baru ikut dilatih.

## Pengujian (Bab IV)

Skrip ada di `docs\pengujian\`. Semua dijalankan dari root proyek dan hanya membaca model dan data; keduanya tidak berubah.

| ID | Uji | Perintah | Keluaran |
|---|---|---|---|
| A1 | Metrik model | tidak ada skrip | `client_pipeline\models\*_evaluation.json` (dari langkah 4) |
| A2 | Sliding window vs per-frame | `venv\Scripts\python docs\pengujian\A2_perframe_vs_window\A2.py` | `A2_tabel.csv` |
| A3 | Model 2 sudut diagonal vs 3 sudut | `venv\Scripts\python docs\pengujian\A3_diagonal_vs_depan\A3.py` | `hasil\*_evaluation_2sudut.json` |
| A4a | Komponen model final | `venv\Scripts\python docs\pengujian\A4_konfigurasi_final\A4a_komponen_model.py` | `A4a_tabel.csv`, `A4a_detail.json`, `A4a_terminal.log` |
| A4b | Panjang window (0,4 sampai 1,0 detik) | `venv\Scripts\python docs\pengujian\A4_konfigurasi_final\A4b_panjang_window.py` | `A4b_tabel.csv`, `A4b_detail.json`, `A4b_terminal.log` |
| B1 | MAE repetisi (Persamaan 12) | `venv\Scripts\python docs\pengujian\B1_repetisi\B1_repetisi.py` | `B1_tabel.csv`, `B1_detail.json`, `B1_terminal.log` |
| C1 | YOLOv5 vs YOLOv11 di browser | `venv\Scripts\python docs\pengujian\C1_yolov5_vs_yolov11\C1_yolo.py --browser chrome` | `C1_tabel.csv`, `C1_detail.json`, `C1_terminal.log` |
| D1 | Antarmuka per modul | tabel skenario `docs\pengujian\D1_antarmuka\D1_skenario.csv` | diisi di Sheets |
| E2 | Pengguna baru | tabel `docs\pengujian\E2_pengguna_baru\E2_tabel.csv` | diisi di Sheets |
| G1 | Contoh kamera diturunkan (Lampiran 3) | tangkapan layar di `docs\pengujian\G1_kamera_diturunkan\` | bukan uji akurasi |

C1 memakai Chrome. Jendela pelabelan kotak orang hanya muncul pada run pertama; hasil pelabelan tersimpan.

## Catatan

- Kalau `import` error soal DLL `onnxruntime` di Windows saat menjalankan script tambahan, tambahkan
  `import torch` di baris paling atas script itu.
