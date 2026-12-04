"""11 sudut sendi dari 33 landmark MediaPipe (Persamaan 1) dan koordinat relatif (Persamaan 6-9)."""
import numpy as np

# 33 nama landmark MediaPipe, urut nomor 0-32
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

VISIBILITY_THRESHOLD = 0.6

# tiga titik (A, B, C) tiap sudut; B adalah titik sudutnya (Tabel L1.1)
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

# sudut utama per latihan: squat lutut, bench press siku, deadlift pinggul (Tabel 3.6)
PRIMARY_ANGLE_BASE_BY_EXERCISE = {
    "squat": "knee_angle",
    "benchpress": "elbow_angle",
    "deadlift": "hip_angle",
}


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


def landmark_xy(row, name):
    return (row[f"{name}_x"], row[f"{name}_y"])


def landmark_xyz(row, name):
    return (row[f"{name}_x"], row[f"{name}_y"], row[f"{name}_z"])


def landmark_point(row, name, use_z=False):
    """Titik (x, y) satu landmark; z ikut hanya bila use_z=True."""
    return landmark_xyz(row, name) if use_z else landmark_xy(row, name)


def landmark_visibility(row, name):
    return row[f"{name}_v"]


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
