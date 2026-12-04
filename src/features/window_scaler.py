"""Normalisasi Min-Max (Persamaan 5) untuk 11 kolom sudut; min dan max dari data latih, koordinat tidak dinormalisasi."""
import re

import numpy as np
import pandas as pd

from src.features.joint_angles import ANGLE_COLUMNS

_FRAME_COL_RE = re.compile(r"^(.+)_f(\d+)$")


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
