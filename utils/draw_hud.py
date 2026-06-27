"""
draw_hud.py
Dibuja el overlay visual sobre el frame BGR de la cámara.
Recibe el frame ya con flip aplicado (Fase 8).
No hace inferencia, no toca landmarks directamente.
"""
import cv2
import numpy as np
from config.settings import (
    HUD_ENABLED, HUD_ZONE_COLOR_ACTIVE, HUD_ZONE_COLOR_INACTIVE,
    HUD_JUMP_LINE_COLOR, HUD_DUCK_LINE_COLOR, HUD_LINE_THICKNESS,
    HUD_ALPHA_ACTIVE, HUD_ALPHA_INACTIVE,
    ZONE_LEFT_LIMIT, ZONE_RIGHT_LIMIT,
    JUMP_THRESHOLD, DUCK_THRESHOLD,
)

def draw_hud(
    frame: np.ndarray,
    current_zone: str,      # "LEFT" | "CENTER" | "RIGHT"
    current_action: str,    # "NONE" | "JUMP" | "DUCK" | "LEFT" | "RIGHT"
    baseline_y: float,      # Y de reposo calibrado (0.0–1.0)
    hip_x: float,           # X actual de cadera (0.0–1.0)
    shoulder_y: float,      # Y actual de hombros (0.0–1.0)
) -> np.ndarray:
    """Devuelve el frame con el HUD superpuesto."""
    if not HUD_ENABLED or baseline_y is None:
        return frame

    h, w = frame.shape[:2]
    overlay = frame.copy()

    # ── 1. FONDOS DE ZONA ─────────────────────────────────────
    x_left  = int(ZONE_LEFT_LIMIT  * w)
    x_right = int(ZONE_RIGHT_LIMIT * w)

    zones = {
        "LEFT":   (0,       x_left),
        "CENTER": (x_left,  x_right),
        "RIGHT":  (x_right, w),
    }

    for zone_name, (x0, x1) in zones.items():
        is_active = (zone_name == current_zone)
        color     = HUD_ZONE_COLOR_ACTIVE if is_active else HUD_ZONE_COLOR_INACTIVE
        alpha     = HUD_ALPHA_ACTIVE      if is_active else HUD_ALPHA_INACTIVE
        cv2.rectangle(overlay, (x0, 0), (x1, h), color, -1)

    # Aplicar transparencia a los fondos de zona
    cv2.addWeighted(overlay, 0.3, frame, 0.7, 0, frame)

    # ── 2. LÍNEAS DIVISORIAS DE ZONA ─────────────────────────
    cv2.line(frame, (x_left,  0), (x_left,  h), HUD_ZONE_COLOR_INACTIVE, HUD_LINE_THICKNESS)
    cv2.line(frame, (x_right, 0), (x_right, h), HUD_ZONE_COLOR_INACTIVE, HUD_LINE_THICKNESS)

    # ── 3. ETIQUETAS DE ZONA ─────────────────────────────────
    font = cv2.FONT_HERSHEY_SIMPLEX
    for zone_name, (x0, x1) in zones.items():
        is_active = (zone_name == current_zone)
        color     = HUD_ZONE_COLOR_ACTIVE if is_active else HUD_ZONE_COLOR_INACTIVE
        label     = f"► {zone_name} ◄" if is_active else zone_name
        ts        = cv2.getTextSize(label, font, 0.5, 1)[0]
        tx        = x0 + (x1 - x0 - ts[0]) // 2
        cv2.putText(frame, label, (tx, h - 12), font, 0.5, color, 2)

    # ── 4. LÍNEA DE SALTO (cyan) ──────────────────────────────
    jump_y_px = int((baseline_y - JUMP_THRESHOLD) * h)
    cv2.line(frame, (0, jump_y_px), (w, jump_y_px), HUD_JUMP_LINE_COLOR, HUD_LINE_THICKNESS)
    cv2.putText(frame, "SALTO", (6, jump_y_px - 5), font, 0.45, HUD_JUMP_LINE_COLOR, 1)

    # ── 5. LÍNEA DE AGACHADO (naranja) ────────────────────────
    duck_y_px = int((baseline_y + DUCK_THRESHOLD) * h)
    cv2.line(frame, (0, duck_y_px), (w, duck_y_px), HUD_DUCK_LINE_COLOR, HUD_LINE_THICKNESS)
    cv2.putText(frame, "AGACHAR", (6, duck_y_px + 14), font, 0.45, HUD_DUCK_LINE_COLOR, 1)

    # ── 6. PUNTO DE POSICIÓN CORPORAL ────────────────────────
    bx = int(hip_x     * w)
    by = int(shoulder_y * h)
    dot_color = HUD_ZONE_COLOR_ACTIVE if current_action != "NONE" else (200, 200, 200)
    cv2.circle(frame, (bx, by), 10, dot_color, -1)
    cv2.circle(frame, (bx, by), 12, (255, 255, 255), 2)

    # ── 7. ETIQUETA DE ACCIÓN ACTUAL ─────────────────────────
    if current_action != "NONE":
        action_colors = {
            "LEFT":  HUD_ZONE_COLOR_ACTIVE,
            "RIGHT": HUD_ZONE_COLOR_ACTIVE,
            "JUMP":  HUD_JUMP_LINE_COLOR,
            "DUCK":  HUD_DUCK_LINE_COLOR,
        }
        acolor = action_colors.get(current_action, (255, 255, 255))
        cv2.putText(frame, f"► {current_action}", (w - 120, 28), font, 0.75, acolor, 2)

    return frame
