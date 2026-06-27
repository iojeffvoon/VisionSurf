# ─────────────────────────────────────────
# CÁMARA
# ─────────────────────────────────────────
CAMERA_INDEX        = 0
CAPTURE_WIDTH       = 640
CAPTURE_HEIGHT      = 480
TARGET_FPS          = 30
BUFFER_SIZE         = 1      # Siempre el frame más reciente

# ─── CORRECCIÓN DE ESPEJO ──────────────────────────
FLIP_CAMERA         = True   # True = corregido, False = espejo original

# ─────────────────────────────────────────
# IA / MEDIAPIPE
# ─────────────────────────────────────────
MODEL_COMPLEXITY    = 1      # 0=Lite, 1=Balanced, 2=Full (se ajusta en hardware_profile)
MIN_DETECTION_CONF  = 0.6
MIN_TRACKING_CONF   = 0.5

# ── SISTEMA DE 3 ZONAS (Lateral) ─────────────────────
ZONE_LEFT_LIMIT     = 0.38   # hip_x < 0.38  → zona LEFT
ZONE_RIGHT_LIMIT    = 0.62   # hip_x > 0.62  → zona RIGHT
                             # 0.38–0.62     → zona CENTER (dead zone)

# ── COOLDOWN Y UMBRALES VERTICALES ────────────────────
VERTICAL_COOLDOWN_MS = 350   # Solo para saltos y agachados
JUMP_THRESHOLD      = 0.06   # Cuánto sube el hombro Y
DUCK_THRESHOLD      = 0.06   # Cuánto baja el hombro Y
GESTURE_COOLDOWN_MS = 300    # (Legacy - será removido pronto)

# ─────────────────────────────────────────
# TECLAS
# ─────────────────────────────────────────
KEY_JUMP   = "up"
KEY_DUCK   = "down"
KEY_LEFT   = "left"
KEY_RIGHT  = "right"

# ── HUD — Líneas Guía Visuales ────────────────────────────────
HUD_ENABLED              = True
HUD_ZONE_COLOR_INACTIVE  = (80, 80, 80)    # Gris — zona no activa (BGR)
HUD_ZONE_COLOR_ACTIVE    = (0, 230, 80)    # Verde — zona donde está el jugador
HUD_JUMP_LINE_COLOR      = (255, 200, 0)   # Cyan — línea umbral de salto
HUD_DUCK_LINE_COLOR      = (0, 120, 255)   # Naranja — línea umbral de agachado
HUD_LINE_THICKNESS       = 2
HUD_ALPHA_ACTIVE         = 0.20            # Opacidad fondo zona activa
HUD_ALPHA_INACTIVE       = 0.07            # Opacidad fondo zona inactiva

# ─────────────────────────────────────────
# UI
# ─────────────────────────────────────────
CALIBRATION_SECONDS = 3