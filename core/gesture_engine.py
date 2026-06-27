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
        self._baseline_y      = None   # Posición Y base de hombros
        self._baseline_x      = None   # Posición X base del torso
        
        # Lateral: Zonas (Edge-trigger)
        self._current_zone    = "CENTER"
        self._prev_zone       = "CENTER"
        
        # Vertical: Estado con histéresis
        self._vertical_state  = "NEUTRAL"
        self._last_vert_time  = 0.0

    def set_baseline(self, landmarks):
        """Fijar posición de reposo."""
        self._baseline_y = shoulder_center_y(landmarks)
        self._baseline_x = hip_center_x(landmarks)

    def _classify_zone(self, x: float) -> str:
        """Divide el frame en 3 zonas absolutas."""
        if x < ZONE_LEFT_LIMIT:
            return "LEFT"
        elif x > ZONE_RIGHT_LIMIT:
            return "RIGHT"
        return "CENTER"

    def evaluate(self, pose: PoseLandmarks) -> GestureState:
        if pose.landmarks is None or self._baseline_y is None:
            return GestureState("NONE", 0.0, {})

        lm        = pose.landmarks
        current_y = shoulder_center_y(lm)
        current_x = hip_center_x(lm) # Ahora usamos X absoluto, no delta
        delta_y   = self._baseline_y - current_y

        action, conf = "NONE", 0.0

        # ── LATERAL: Edge-trigger por cambio de zona ──────────────
        new_zone = self._classify_zone(current_x)
        if new_zone != self._current_zone:
            if new_zone == "LEFT":
                action, conf = "LEFT", 1.0
            elif new_zone == "RIGHT":
                action, conf = "RIGHT", 1.0
            elif new_zone == "CENTER":
                # Retorno Elástico: Compensar para volver al carril medio del juego
                if self._current_zone == "LEFT":
                    action, conf = "RIGHT", 1.0
                elif self._current_zone == "RIGHT":
                    action, conf = "LEFT", 1.0
            
            self._prev_zone    = self._current_zone
            self._current_zone = new_zone

        # ── VERTICAL: Edge-trigger con histéresis ─────────────────
        if action == "NONE":
            now = time.time()
            cooldown_ok = (now - self._last_vert_time) > (VERTICAL_COOLDOWN_MS / 1000)

            if cooldown_ok:
                if delta_y > JUMP_THRESHOLD and self._vertical_state != "UP":
                    action, conf          = "JUMP", min(delta_y / (JUMP_THRESHOLD * 2), 1.0)
                    self._vertical_state  = "UP"
                    self._last_vert_time  = now
                elif delta_y < -DUCK_THRESHOLD and self._vertical_state != "DOWN":
                    action, conf          = "DUCK", min(abs(delta_y) / (DUCK_THRESHOLD * 2), 1.0)
                    self._vertical_state  = "DOWN"
                    self._last_vert_time  = now
                elif abs(delta_y) < JUMP_THRESHOLD * 0.5:
                    # Reset al volver a zona muerta (evita fire continuo si se queda arriba)
                    self._vertical_state = "NEUTRAL"

        return GestureState(action, conf, {
            "hip_x":      round(current_x, 4),
            "zone":       self._current_zone,
            "prev_zone":  self._prev_zone,
            "delta_y":    round(delta_y, 4),
            "vert_state": self._vertical_state,
        })