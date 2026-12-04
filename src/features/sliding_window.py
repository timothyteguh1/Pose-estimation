"""Sliding window: 15 frame berurutan dalam satu run menjadi satu baris fitur (Persamaan 2 dan 3)."""
import numpy as np
import pandas as pd

from src.features.joint_angles import (
    ANGLE_COLUMNS,
    POSE_LANDMARK_NAMES,
    VISIBILITY_THRESHOLD,
    compute_frame_angles,
    compute_relative_coordinates,
)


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


def split_runs_by_frame_fraction(runs, front_fraction):
    """Pembagi run per video (tidak dipakai jalur utama; pembagian sekarang per run lintas video)."""
    total = sum(e - s for s, e in runs)
    target = round(total * front_fraction)
    front, back = [], []
    accumulated = 0
    for s, e in runs:
        length = e - s
        if accumulated >= target:
            back.append((s, e))
            continue
        remaining_needed = target - accumulated
        if length <= remaining_needed:
            front.append((s, e))
            accumulated += length
        else:
            cut = s + remaining_needed
            if remaining_needed > 0:
                front.append((s, cut))
            if cut < e:
                back.append((cut, e))
            accumulated = target
    return front, back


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


def find_usable_runs(feat_df):
    """Run dari penanda usable saja, untuk video yang belum dilabel (tidak dipakai jalur utama)."""
    ok = feat_df["usable"].to_numpy()
    runs = []
    run_start = None
    for i in range(len(feat_df)):
        if ok[i]:
            if run_start is None:
                run_start = i
        else:
            if run_start is not None:
                runs.append((run_start, i))
            run_start = None
    if run_start is not None:
        runs.append((run_start, len(feat_df)))
    return runs


def build_inference_windows(df, feat_df, runs, window_sec, stride=1, coord_mode="mean"):
    """Window tanpa label dari video baru (tidak dipakai jalur utama)."""
    fps = float(df["fps"].iloc[0]) if "fps" in df.columns else 30.0
    # Persamaan 2: panjang window (frame)
    swl = max(1, round(fps * window_sec))

    windows = []
    for run_start, run_end in runs:
        run_len = run_end - run_start
        if run_len < swl:
            continue
        swm = run_len - swl + 1
        for w_start in range(run_start, run_start + swm, stride):
            window_feat = feat_df.iloc[w_start:w_start + swl]

            angle_block = {}
            for f in range(swl):
                for col in ANGLE_COLUMNS:
                    angle_block[f"{col}_f{f}"] = window_feat[col].iloc[f]

            coord_block = {}
            for name in POSE_LANDMARK_NAMES:
                for axis in ("x", "y", "z", "v"):
                    col = f"{name}_{axis}"
                    if coord_mode == "mean":
                        coord_block[f"coord_mean_{col}"] = window_feat[col].mean()
                    else:
                        for f in range(swl):
                            coord_block[f"coord_{col}_f{f}"] = window_feat[col].iloc[f]

            # buang window yang memuat NaN
            if any(v != v for v in angle_block.values()) or any(v != v for v in coord_block.values()):
                continue

            row = {
                "start_frame_idx": int(df["frame_idx"].iloc[w_start]),
                "end_frame_idx": int(df["frame_idx"].iloc[w_start + swl - 1]),
                "window_len_frames": swl,
                "fps": fps,
            }
            row.update(angle_block)
            row.update(coord_block)
            windows.append(row)

    if not windows:
        return None
    return pd.DataFrame(windows)


def build_windows_for_video(df, window_sec, stride=1, visibility_threshold=VISIBILITY_THRESHOLD):
    """Semua window satu video tanpa pembagian train dan test (tidak dipakai jalur utama)."""
    df = df.reset_index(drop=True)
    feat_df = compute_frame_features(df, visibility_threshold)
    runs = find_valid_runs(df, feat_df)
    return build_windows_from_runs(df, feat_df, runs, window_sec, stride)
