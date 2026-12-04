"""Bangun dataset: sudut per frame, run, pembagian train dan test per run, normalisasi, window, flip; hasilnya tabel train dan test."""
import argparse
import json
import pickle
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.features.joint_angles import ANGLE_COLUMNS, POSE_LANDMARK_NAMES
from src.features.sliding_window import (
    build_windows_from_runs,
    compute_frame_features,
    find_valid_runs,
)
from src.features.window_scaler import WindowFeatureScaler
from src.io_utils import atomic_write_csv

REPO_ROOT = Path(__file__).resolve().parents[2]
EXTRACTED_DIR = REPO_ROOT / "data" / "extracted_landmarks"
WINDOWED_DIR = REPO_ROOT / "data" / "windowed_features"
SPLITS_DIR = WINDOWED_DIR / "splits"
MODELS_DIR = REPO_ROOT / "models"

META_COLUMNS = [
    "window_id", "exercise", "posture_class", "participant_id", "camera_angle",
    "take", "source_video", "class", "phase", "split",
    "start_frame_idx", "end_frame_idx", "start_timestamp_sec", "window_len_frames", "fps",
]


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


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("exercise", choices=["squat", "benchpress", "deadlift"])
    parser.add_argument("--window-sec", type=float, default=1.0,
                         help="durasi window dalam detik (Persamaan 2).")
    parser.add_argument("--stride", type=int, default=1,
                         help="pergeseran antar window dalam frame (bawaan 1).")
    parser.add_argument("--visibility-threshold", type=float, default=0.6)
    parser.add_argument("--max-fragment-gap", type=int, default=5,
                         help="run kelas sama berurutan dgn gap <= sekian frame dianggap "
                              "1 repetisi terpecah, digabung jadi 1 unit alokasi train/test")
    parser.add_argument("--test-size", type=float, default=0.3)
    parser.add_argument("--random-state", type=int, default=42)
    parser.add_argument("--use-z", action="store_true",
                         help="hanya untuk pembanding (bawaan 2D) -- "
                              "pakai (x,y,z) utk hitung 11 angle. Output ke file '_3d'.")
    parser.add_argument("--coord-mode", choices=["flatten", "mean"], default="mean",
                         help="'mean' = produksi (default), koordinat dirata-rata 1 angka/window. "
                              "'flatten' = eksperimen pembanding saja, output ke file '_flatten'.")
    parser.add_argument("--coord-relative", action="store_true",
                         help="tambah fitur koordinat relatif hip-centered (Lee et al., 2026, "
                              "Sensors 26(2):392) -- lihat joint_angles.compute_relative_coordinates.")
    parser.add_argument("--flip-augment", action="store_true",
                         help="gandakan window TRAIN dgn versi flip horizontal (Zhu & Zhu, 2021, "
                              "Traitement du Signal 38(2):529-538) -- TIDAK diterapkan ke test.")
    args = parser.parse_args()
    tag = args.exercise
    if args.use_z:
        tag += "_3d"
    if args.coord_mode == "flatten":
        tag += "_flatten"

    ready, skipped = find_labeled_videos(args.exercise)
    print(f"=== {args.exercise}: {len(ready)} video siap, {len(skipped)} video dilewati ===")
    for p, reason in skipped:
        print(f"[skip] {p.name}: {reason}")
    if not ready:
        print("Tidak ada video yang siap diproses.")
        return

    out_dir = WINDOWED_DIR / args.exercise
    out_dir.mkdir(parents=True, exist_ok=True)
    # seed 42 (Tabel 3.4)
    rng = np.random.RandomState(args.random_state)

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

    if not train_parts and not test_parts:
        print("Tidak ada window yang dihasilkan sama sekali.")
        return

    # semua video harus punya panjang window yang sama
    all_lens = {int(w["window_len_frames"].iloc[0]) for w in (train_parts + test_parts)}
    if len(all_lens) > 1:
        print(f"\n[error] video-video ini punya window_len_frames (swl) BEDA: {sorted(all_lens)} "
              f"-- kemungkinan fps video tidak seragam. Tidak bisa digabung jadi 1 dataset "
              f"(kolom fitur bakal beda struktur / NaN diam-diam). Samakan dulu fps video "
              f"(re-export/convert) atau proses terpisah, baru jalankan lagi.")
        return

    train_df = pd.concat(train_parts, ignore_index=True) if train_parts else pd.DataFrame()
    test_df = pd.concat(test_parts, ignore_index=True) if test_parts else pd.DataFrame()
    total = len(train_df) + len(test_df)

    print(f"\n=== Total {total} window dari {len(ready)} video "
          f"(train={len(train_df)}, test={len(test_df)}) ===")
    if total:
        print(f"Proporsi aktual: train={len(train_df)/total*100:.1f}%, test={len(test_df)/total*100:.1f}%")

    if train_df.empty or test_df.empty:
        print("[error] train atau test kosong -- tidak bisa lanjut normalisasi/simpan.")
        return

    window_len = int(train_df["window_len_frames"].iloc[0])
    feat_cols = feature_columns(window_len, coord_mode=args.coord_mode, coord_relative=args.coord_relative)

    # langkah 5: flip horizontal, hanya data latih (Persamaan 10)
    if args.flip_augment:
        from src.features.augmentation import flip_horizontal
        flipped = flip_horizontal(train_df)
        flipped["window_id"] = flipped["window_id"] + "_flip"
        train_df = pd.concat([train_df, flipped], ignore_index=True)
        print(f"\n[ok] flip-augment: train digandakan jadi {len(train_df)} window")

    print(f"\nDistribusi kelas train:\n{train_df['class'].value_counts().to_string()}")
    print(f"\nDistribusi kelas test:\n{test_df['class'].value_counts().to_string()}")

    missing = set(train_df["class"].unique()) - set(test_df["class"].unique())
    if missing:
        print(f"\n[error] kelas berikut 0 sampel di test: {missing} -- cek datanya!")
    else:
        print("\n[ok] semua kelas train ada juga di test.")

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
    # simpan rasio lebar:tinggi video latih
    import cv2
    from src.extraction.label_phase import find_source_video
    from src.io_utils import open_video_capture
    raw_video_path = find_source_video(args.exercise, f"{ready[0].stem}.mp4")
    training_aspect_ratio = None
    if raw_video_path is not None:
        cap = open_video_capture(str(raw_video_path))  # dimensi setelah rotasi diterapkan
        vw = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        vh = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        cap.release()
        if vw > 0 and vh > 0:
            training_aspect_ratio = vw / vh
    if training_aspect_ratio is None:
        print(f"[warn] tidak bisa baca dimensi video raw ({raw_video_path}) -- "
              f"training_video_aspect_ratio tidak disimpan")

    config_path = MODELS_DIR / f"{tag}_feature_config.json"
    with open(config_path, "w") as f:
        json.dump({
            "exercise": args.exercise,
            "use_z": args.use_z,
            "window_sec": args.window_sec,
            "stride": args.stride,
            "visibility_threshold": args.visibility_threshold,
            "training_video_aspect_ratio": training_aspect_ratio,
            "coord_relative": args.coord_relative,
            "flip_augment": args.flip_augment,
            "feat_cols": feat_cols,
        }, f, indent=2)
    print(f"[ok] disimpan: {scaler_path}")
    print(f"[ok] disimpan: {config_path}")


if __name__ == "__main__":
    main()
