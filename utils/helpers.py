"""
Funciones matemáticas puras. Sin side effects. Fáciles de testear.
Usa índices de MediaPipe Pose: https://developers.google.com/mediapipe/solutions/vision/pose_landmarker
"""
import numpy as np
import cv2

# Índices MediaPipe relevantes
LEFT_SHOULDER  = 11
RIGHT_SHOULDER = 12
LEFT_HIP       = 23
RIGHT_HIP      = 24

def shoulder_center_y(landmarks) -> float:
    """Y promedio de ambos hombros. Normalizado 0–1 (MediaPipe ya normaliza)."""
    return (landmarks[LEFT_SHOULDER].y + landmarks[RIGHT_SHOULDER].y) / 2

def hip_center_x(landmarks) -> float:
    """X promedio de ambas caderas."""
    return (landmarks[LEFT_HIP].x + landmarks[RIGHT_HIP].x) / 2

def torso_angle_deg(landmarks) -> float:
    """Ángulo de inclinación lateral del torso (grados)."""
    ls = np.array([landmarks[LEFT_SHOULDER].x,  landmarks[LEFT_SHOULDER].y])
    rs = np.array([landmarks[RIGHT_SHOULDER].x, landmarks[RIGHT_SHOULDER].y])
    delta = rs - ls
    return float(np.degrees(np.arctan2(delta[1], delta[0])))

def resize_frame(frame: np.ndarray, w: int, h: int) -> np.ndarray:
    """Reduce resolución para procesamiento IA. Más rápido que la resolución nativa."""
    return cv2.resize(frame, (w, h), interpolation=cv2.INTER_AREA)