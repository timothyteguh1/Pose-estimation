"""Deteksi orang dengan YOLO11n (model COCO siap pakai, tidak dilatih ulang)."""
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
MODELS_DIR = REPO_ROOT / "models"
DEFAULT_WEIGHTS = MODELS_DIR / "yolo11n.pt"  # varian nano
COCO_PERSON_CLASS = 0  # kelas 0 di COCO = orang

# rasio 9:16 video latih (1080x1920, portrait), Tabel 3.4
TRAINING_VIDEO_ASPECT_RATIO = 1080 / 1920


class PersonDetector:
    def __init__(self, weights_path=DEFAULT_WEIGHTS, confidence_threshold=0.7):
        from ultralytics import YOLO  # impor di sini supaya modul lain tidak ikut memuat YOLO
        MODELS_DIR.mkdir(parents=True, exist_ok=True)
        self.model = YOLO(str(weights_path))  # muat bobot (diunduh otomatis kalau belum ada)
        self.confidence_threshold = confidence_threshold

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


def crop_bbox(frame, bbox, padding_ratio=0.0):
    """Potong frame ke kotak orang yang sudah diperbesar (saat ini tidak dipanggil)."""
    h, w = frame.shape[:2]
    x1, y1, x2, y2 = expand_bbox(bbox, padding_ratio, w, h)
    return frame[y1:y2, x1:x2].copy()  # .copy() agar gambar di atas potongan tidak mengubah frame asli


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
