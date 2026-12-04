"""Ekstraksi pose dari video mentah ke CSV per frame (versi pertama; dipakai migrate_labels untuk fungsi bantu)."""
import argparse
import sys
from pathlib import Path

# torch harus diimpor lebih dulu di Windows (menghindari error DLL)
import torch  # noqa: F401

import cv2
import mediapipe as mp
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.extraction.filename_parser import FilenameParseError, parse_video_filename
from src.features.joint_angles import POSE_LANDMARK_NAMES
from src.io_utils import atomic_write_csv, open_video_capture

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_OUT_DIR = REPO_ROOT / "data" / "extracted_landmarks"
RAW_VIDEOS_DIR = REPO_ROOT / "data" / "raw_videos"

LANDMARK_COLUMNS = [
    f"{name}_{axis}" for name in POSE_LANDMARK_NAMES for axis in ("x", "y", "z", "v")
]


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


TASKS_API_MODEL_PATH = (
    REPO_ROOT / "client_pipeline" / "models" / "pose_landmarker_full.task"
)


def extract_one_video(video_path, min_detection_confidence, min_tracking_confidence,
                        use_yolo_crop=False, yolo_confidence=0.7, crop_padding=0.75,
                        mediapipe_variant="legacy"):
    """Jalankan MediaPipe Pose pada tiap frame satu video; opsi YOLO crop dan varian MediaPipe (legacy atau tasks)."""
    cap = open_video_capture(str(video_path))
    if not cap.isOpened():
        raise RuntimeError(f"gagal membuka video: {video_path}")

    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    rows = []

    detector = None
    expand_bbox_fn = None
    training_aspect_ratio = None
    if use_yolo_crop:
        from src.detection.yolo_detector import PersonDetector, expand_bbox, TRAINING_VIDEO_ASPECT_RATIO
        detector = PersonDetector(confidence_threshold=yolo_confidence)
        expand_bbox_fn = expand_bbox
        training_aspect_ratio = TRAINING_VIDEO_ASPECT_RATIO

    if mediapipe_variant == "tasks":
        from mediapipe.tasks.python import BaseOptions
        from mediapipe.tasks.python.vision import PoseLandmarker, PoseLandmarkerOptions, RunningMode
        pose_ctx = PoseLandmarker.create_from_options(PoseLandmarkerOptions(
            base_options=BaseOptions(model_asset_path=str(TASKS_API_MODEL_PATH)),
            running_mode=RunningMode.VIDEO,
            num_poses=1,
            min_pose_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence,
        ))
    else:
        pose_ctx = mp.solutions.pose.Pose(
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence,
        )

    with pose_ctx as pose:
        frame_idx = 0
        while True:
            ok, frame = cap.read()
            if not ok:
                break

            bbox = None
            pose_input = frame
            if use_yolo_crop:
                bbox = detector.detect(frame)
                if bbox:
                    h, w = frame.shape[:2]
                    crop_box = expand_bbox_fn(bbox, crop_padding, w, h,
                                                target_aspect_ratio=training_aspect_ratio)
                    pose_input = frame[crop_box[1]:crop_box[3], crop_box[0]:crop_box[2]].copy()

            image = cv2.cvtColor(pose_input, cv2.COLOR_BGR2RGB)

            row = {
                "frame_idx": frame_idx,
                "timestamp_sec": frame_idx / fps,
            }
            landmarks = None
            # YOLO tidak menemukan orang: isi NaN
            if not use_yolo_crop or bbox:
                if mediapipe_variant == "tasks":
                    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=image)
                    result = pose.detect_for_video(mp_image, int(row["timestamp_sec"] * 1000))
                    if result.pose_landmarks:
                        landmarks = result.pose_landmarks[0]
                else:
                    image.flags.writeable = False
                    # MediaPipe tetap dipanggil tiap frame (pelacak internalnya butuh itu)
                    results = pose.process(image)
                    if results.pose_landmarks is not None:
                        landmarks = results.pose_landmarks.landmark

            if landmarks is not None:
                for name, lm in zip(POSE_LANDMARK_NAMES, landmarks):
                    row[f"{name}_x"] = lm.x
                    row[f"{name}_y"] = lm.y
                    row[f"{name}_z"] = lm.z
                    row[f"{name}_v"] = lm.visibility
            else:
                for col in LANDMARK_COLUMNS:
                    row[col] = float("nan")

            rows.append(row)
            frame_idx += 1

    cap.release()
    return pd.DataFrame(rows), fps


def _relative_output_subpath(video_path, exercise):
    """Lokasi CSV mengikuti lokasi video mentah (subfolder ikut)."""
    exercise_root = RAW_VIDEOS_DIR / exercise
    try:
        rel = video_path.resolve().relative_to(exercise_root.resolve())
    except ValueError:
        rel = Path(video_path.name)
    return rel.with_suffix(".csv")


def process_video(video_path, out_dir, min_detection_confidence, min_tracking_confidence, force=False,
                   use_yolo_crop=False, yolo_confidence=0.7, crop_padding=0.75,
                   mediapipe_variant="legacy"):
    try:
        meta = parse_video_filename(video_path)
    except FilenameParseError as e:
        print(f"[skip] {e}")
        return None

    out_path = Path(out_dir) / meta["exercise"] / _relative_output_subpath(video_path, meta["exercise"])
    if out_path.exists() and not force:
        existing = pd.read_csv(out_path, nrows=1)
        if "phase" in existing.columns:
            print(f"[skip] {out_path.name} sudah pernah dilabeli (ada kolom 'phase') -- "
                  f"tidak ditimpa. Pakai --force kalau memang mau ekstrak ulang (label lama akan HILANG). "
                  f"Utk video yg SUDAH dilabeli dan mau migrasi ke use_yolo_crop=True TANPA kehilangan "
                  f"label, pakai scripts/migrate_yolo_crop.py (menggabung ulang, bukan menimpa polos).")
            return None

    print(f"[extract] {video_path.name} (exercise={meta['exercise']}, "
          f"posture_class={meta['posture_class']}, camera_angle={meta['camera_angle']}, "
          f"take={meta['take']})")

    df, fps = extract_one_video(video_path, min_detection_confidence, min_tracking_confidence,
                                  use_yolo_crop=use_yolo_crop, yolo_confidence=yolo_confidence,
                                  crop_padding=crop_padding, mediapipe_variant=mediapipe_variant)
    for key, value in meta.items():
        df[key] = value
    df["fps"] = fps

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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", help="video file(s) atau folder berisi video")
    parser.add_argument("--out-dir", default=str(DEFAULT_OUT_DIR))
    parser.add_argument("--min-detection-confidence", type=float, default=0.5)
    parser.add_argument("--min-tracking-confidence", type=float, default=0.5)
    parser.add_argument("--force", action="store_true",
                         help="ekstrak ulang walau CSV tujuan sudah pernah dilabeli (label lama akan HILANG)")
    parser.add_argument("--use-yolo-crop", action="store_true",
                         help="YOLO cari orang dan crop dulu sebelum MediaPipe. "
                              "Bawaan mati (frame utuh), hanya untuk pembanding.")
    parser.add_argument("--yolo-confidence", type=float, default=0.7)
    parser.add_argument("--crop-padding", type=float, default=0.75)
    parser.add_argument("--mediapipe-variant", choices=["legacy", "tasks"], default="legacy",
                         help="'legacy' (bawaan) = mp.solutions.pose. "
                              "'tasks' = PoseLandmarker Tasks API, varian yang sama dengan MediaPipe di browser.")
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
            force=args.force, use_yolo_crop=args.use_yolo_crop,
            yolo_confidence=args.yolo_confidence, crop_padding=args.crop_padding,
            mediapipe_variant=args.mediapipe_variant,
        )
        if out_path is not None:
            results.append(out_path)

    print(f"\nSelesai: {len(results)}/{len(videos)} video berhasil diekstrak.")


if __name__ == "__main__":
    main()
