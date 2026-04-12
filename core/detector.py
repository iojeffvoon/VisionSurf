"""
Capa de Inferencia.
- Modo Lite:  MediaPipe Pose (CPU).
- Modo Pro:   NVIDIA Maxine (GPU RTX).
Se selecciona automáticamente en hardware_profile.py
"""
import mediapipe as mp
from config.settings import MODEL_COMPLEXITY, MIN_DETECTION_CONF, MIN_TRACKING_CONF

class PoseDetector:
    def __init__(self):
        self._pose = mp.solutions.pose.Pose(
            model_complexity      = MODEL_COMPLEXITY,
            min_detection_confidence = MIN_DETECTION_CONF,
            min_tracking_confidence  = MIN_TRACKING_CONF,
            smooth_landmarks      = True,   # Reduce jitter
        )

    def process(self, raw_frame: RawFrame) -> PoseLandmarks:
        results = self._pose.process(raw_frame.image_rgb)
        lm = results.pose_landmarks
        confidence = 0.0
        if lm:
            confidence = sum(p.visibility for p in lm.landmark) / 33
        return PoseLandmarks(
            landmarks  = lm.landmark if lm else None,
            confidence = confidence,
            raw_frame  = raw_frame
        )

    def close(self):
        self._pose.close()