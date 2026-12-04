"""Fungsi bantu: buka video dan simpan CSV."""
import os
import tempfile
from pathlib import Path

import cv2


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
