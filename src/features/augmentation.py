"""Augmentasi flip horizontal untuk data latih saja (Persamaan 10)."""
import pandas as pd

from src.features.joint_angles import (
    LEFT_RIGHT_ANGLE_PAIRS,
    LEFT_RIGHT_LANDMARK_PAIRS,
    POSE_LANDMARK_NAMES,
    compute_relative_coordinates,
)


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
