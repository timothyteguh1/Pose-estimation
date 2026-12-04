"""Teks peringatan untuk tiap kesalahan postur (enam pesan)."""
from pathlib import Path

AUDIO_DIR = Path(__file__).resolve().parent.parent.parent / "assets" / "audio"

WARNING_MESSAGES = {
    "squat_kneeinward": "Jaga lutut tetap sejajar ujung kaki, jangan sampai masuk ke dalam",
    "squat_backbend": "Jaga punggung tetap tegak, jangan membungkuk ke depan",
    "deadlift_backround": "Pertahankan punggung lurus/netral, jangan membulat",
    "deadlift_armsspread": "Posisikan tangan selebar bahu, jangan terlalu lebar",
    "benchpress_headbacklift": "Jaga kepala dan punggung tetap menempel di bench, jangan terangkat",
    "benchpress_armsspread": "Jaga pegangan tangan tidak terlalu lebar",
}


def get_warning_key(predicted_class):
    """Ubah nama kelas (mis. squat_backbend_concentric) jadi kunci pesan (squat_backbend); kelas benar tidak punya pesan."""
    if predicted_class is None:
        return None
    key = predicted_class.rsplit("_", 1)[0]
    if "_correct" in key:
        return None
    return key


def get_warning(predicted_class):
    """Teks peringatan untuk kelas itu, atau None bila tidak perlu."""
    key = get_warning_key(predicted_class)
    if key is None:
        return None
    return WARNING_MESSAGES.get(key)


def get_warning_audio_path(predicted_class):
    """Lokasi mp3 peringatan di assets/audio (tidak dipakai aplikasi web; audio diputar dari frontend)."""
    key = get_warning_key(predicted_class)
    if key is None:
        return None
    path = AUDIO_DIR / f"{key}.mp3"
    return path if path.exists() else None
