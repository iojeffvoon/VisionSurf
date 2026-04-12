"""
Capa de Lógica.
Recibe PoseLandmarks, devuelve GestureState.
NUNCA toca el teclado. NUNCA accede a la cámara.
"""
import time
from dataclasses import dataclass
from config.settings import *
from utils.helpers import shoulder_center_y, hip_center_x
from core.detector import PoseLandmarks

@dataclass
class GestureState:
    action: str            # "NONE" | "JUMP" | "DUCK" | "LEFT" | "RIGHT"
    confidence: float      # 0.0 - 1.0
    debug_info: dict       # Datos crudos para mostrar en el dashboard

class GestureEngine:
    def __init__(self):
        self._baseline_y  = None   # Posición Y base de hombros (calibración)
        self._baseline_x  = None   # Posición X base del torso
        self._last_action_time = 0.0

    def set_baseline(self, landmarks):
        """Llamado por el calibrador para fijar la posición de reposo."""
        self._baseline_y = shoulder_center_y(landmarks)
        self._baseline_x = hip_center_x(landmarks)

    def evaluate(self, pose: PoseLandmarks) -> GestureState:
        if pose.landmarks is None or self._baseline_y is None:
            return GestureState("NONE", 0.0, {})

        lm = pose.landmarks
        current_y  = shoulder_center_y(lm)
        current_x  = hip_center_x(lm)
        delta_y    = self._baseline_y - current_y  # positivo = subió (salto)
        delta_x    = current_x - self._baseline_x  # positivo = derecha

        now     = time.time()
        cooldown_ok = (now - self._last_action_time) > (GESTURE_COOLDOWN_MS / 1000)

        action, conf = "NONE", 0.0
        if cooldown_ok:
            if delta_y > JUMP_THRESHOLD:
                action, conf = "JUMP",  min(delta_y / (JUMP_THRESHOLD * 2), 1.0)
            elif delta_y < -DUCK_THRESHOLD:
                action, conf = "DUCK",  min(abs(delta_y) / (DUCK_THRESHOLD * 2), 1.0)
            elif delta_x > LEAN_THRESHOLD:
                action, conf = "RIGHT", min(delta_x / (LEAN_THRESHOLD * 2), 1.0)
            elif delta_x < -LEAN_THRESHOLD:
                action, conf = "LEFT",  min(abs(delta_x) / (LEAN_THRESHOLD * 2), 1.0)

            if action != "NONE":
                self._last_action_time = now

        return GestureState(action, conf, {
            "delta_y": round(delta_y, 4),
            "delta_x": round(delta_x, 4),
            "baseline_y": round(self._baseline_y, 4),
            "current_y": round(current_y, 4),
        })