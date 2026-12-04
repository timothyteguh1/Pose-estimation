"""Hitung repetisi dari sudut utama: cari puncak dan lembah (prominence, jarak minimum) dengan gerbang cosine similarity (Persamaan 4)."""
import numpy as np


def _cosine_similarity(a, b):
    """Persamaan 4: cosine similarity dua vektor sudut; sudut kosong (NaN) diabaikan, minimal 3 sudut terisi."""
    keys = [k for k in a if k in b and a[k] == a[k] and b[k] == b[k]]  # k==k -> bukan NaN
    if len(keys) < 3:  # kurang dari 3 sudut terisi: tidak dibandingkan
        return None
    va = np.array([a[k] for k in keys], dtype=float)
    vb = np.array([b[k] for k in keys], dtype=float)
    denom = np.linalg.norm(va) * np.linalg.norm(vb)
    if denom == 0:
        return None
    return float(np.clip(np.dot(va, vb) / denom, -1.0, 1.0))


RISING = "rising"
FALLING = "falling"

# Tabel 3.6: prominence (derajat) dan jarak minimum (detik) per latihan
REP_COUNTING_PARAMS = {
    "squat": {"min_prominence_deg": 12.0, "min_distance_sec": 1.6},
    "benchpress": {"min_prominence_deg": 12.0, "min_distance_sec": 1.6},
    "deadlift": {"min_prominence_deg": 14.0, "min_distance_sec": 1.6},
}


class OnlineRepCounter:
    """Hitung repetisi per frame: satu repetisi = puncak terkonfirmasi setelah ada lembah (Tabel 3.6)."""

    def __init__(self, exercise, min_prominence_deg=None, min_distance_sec=None,
                 smooth_window=5, min_pattern_similarity=None):
        params = REP_COUNTING_PARAMS.get(
            exercise, {"min_prominence_deg": 40.0, "min_distance_sec": 0.8})
        self.exercise = exercise
        self.min_prominence_deg = (min_prominence_deg if min_prominence_deg is not None
                                    else params["min_prominence_deg"])
        self.min_distance_sec = (min_distance_sec if min_distance_sec is not None
                                  else params["min_distance_sec"])
        self.smooth_window = smooth_window
        self.min_pattern_similarity = min_pattern_similarity  # None = gerbang cosine mati

        self._history = []  # riwayat sudut untuk rata-rata bergerak (5 frame)
        self._last_valid_angle = None  # sudut valid terakhir (dipakai bila sudut kosong)
        self.rep_count = 0
        self.rejected_by_pattern = 0  # jumlah kandidat yang ditolak gerbang cosine
        self._direction = None  # RISING / FALLING / None (belum cukup data)
        self._extreme_value = None
        self._extreme_time = None
        self._extreme_feature_vector = None  # 11 sudut pada titik ekstrem saat ini
        # jarak minimum dicek terpisah untuk puncak dan lembah
        self._last_peak_time = None
        self._last_valley_time = None
        self._seen_valley = False  # rep pertama butuh lembah dulu, baru puncak dihitung
        self._peak_template = None  # 11 sudut di puncak pertama (acuan cosine)
        self._valley_template = None  # idem untuk lembah

    def _smoothed(self, raw_angle):
        self._history.append(raw_angle)
        if len(self._history) > self.smooth_window:
            self._history.pop(0)
        return float(np.mean(self._history))

    def update(self, raw_angle, timestamp_sec, feature_vector=None):
        # feature_vector: 11 sudut frame ini, hanya dipakai gerbang cosine (Persamaan 4)

        # sudut kosong: pakai sudut valid terakhir
        is_nan = raw_angle is None or (isinstance(raw_angle, float) and np.isnan(raw_angle))
        if is_nan:
            if self._last_valid_angle is None:
                return  # belum ada sudut valid: lewati
            raw_angle = self._last_valid_angle
        else:
            self._last_valid_angle = raw_angle
        # rata-rata bergerak 5 frame (Tabel 3.6)
        angle = self._smoothed(raw_angle)

        if self._direction is None:
            self._direction = RISING  # arah awal: naik (dikoreksi sendiri oleh data berikutnya)
            self._extreme_value = angle
            self._extreme_time = timestamp_sec
            self._extreme_feature_vector = feature_vector
            return

        # arah naik: cari puncak; arah turun: cari lembah
        if self._direction == RISING:
            if angle >= self._extreme_value:
                self._extreme_value = angle
                self._extreme_time = timestamp_sec
                self._extreme_feature_vector = feature_vector
            # turun sebesar prominence dari puncak: puncak terkonfirmasi
            elif self._extreme_value - angle >= self.min_prominence_deg:
                self._confirm_extreme("peak", timestamp_sec, self._extreme_feature_vector)
                self._direction = FALLING
                self._extreme_value = angle
                self._extreme_time = timestamp_sec
                self._extreme_feature_vector = feature_vector
        else:  # FALLING
            if angle <= self._extreme_value:
                self._extreme_value = angle
                self._extreme_time = timestamp_sec
                self._extreme_feature_vector = feature_vector
            # naik sebesar prominence dari lembah: lembah terkonfirmasi
            elif angle - self._extreme_value >= self.min_prominence_deg:
                self._confirm_extreme("valley", timestamp_sec, self._extreme_feature_vector)
                self._direction = RISING
                self._extreme_value = angle
                self._extreme_time = timestamp_sec
                self._extreme_feature_vector = feature_vector

    def _confirm_extreme(self, kind, timestamp_sec, feature_vector=None):
        last_time = self._last_peak_time if kind == "peak" else self._last_valley_time
        if last_time is not None and timestamp_sec - last_time < self.min_distance_sec:
            return  # terlalu dekat dengan titik balik sejenis sebelumnya: abaikan
        if kind == "peak":
            self._last_peak_time = timestamp_sec
        else:
            self._last_valley_time = timestamp_sec

        # gerbang cosine (Persamaan 4): bandingkan dengan titik ekstrem sejenis yang pertama
        if self.min_pattern_similarity is not None and feature_vector is not None:
            template = self._peak_template if kind == "peak" else self._valley_template
            if template is None:
                # titik ekstrem pertama menjadi acuan dan langsung lolos
                if kind == "peak":
                    self._peak_template = feature_vector
                else:
                    self._valley_template = feature_vector
            else:
                sim = _cosine_similarity(feature_vector, template)
                if sim is not None and sim < self.min_pattern_similarity:
                    self.rejected_by_pattern += 1
                    return  # pola beda dari acuan: bukan repetisi

        # satu repetisi = puncak terkonfirmasi setelah ada lembah
        if kind == "valley":
            self._seen_valley = True
        elif kind == "peak" and self._seen_valley:
            self.rep_count += 1
