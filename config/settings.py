# ─────────────────────────────────────────
# CÁMARA
# ─────────────────────────────────────────
CAMERA_INDEX        = 0
CAPTURE_WIDTH       = 640
CAPTURE_HEIGHT      = 480
TARGET_FPS          = 30
BUFFER_SIZE         = 1      # Siempre el frame más reciente

# ─────────────────────────────────────────
# IA / MEDIAPIPE
# ─────────────────────────────────────────
MODEL_COMPLEXITY    = 1      # 0=Lite, 1=Balanced, 2=Full (se ajusta en hardware_profile)
MIN_DETECTION_CONF  = 0.6
MIN_TRACKING_CONF   = 0.5

# ─────────────────────────────────────────
# GESTOS — Umbrales (ajusta en calibración)
# ─────────────────────────────────────────
JUMP_THRESHOLD      = 0.06   # Cuánto sube el hombro Y (fracción de pantalla)
DUCK_THRESHOLD      = 0.06   # Cuánto baja el hombro Y
LEAN_THRESHOLD      = 0.08   # Desplazamiento lateral del torso
GESTURE_COOLDOWN_MS = 300    # Milisegundos mínimos entre dos gestos consecutivos

# ─────────────────────────────────────────
# TECLAS
# ─────────────────────────────────────────
KEY_JUMP   = "up"
KEY_DUCK   = "down"
KEY_LEFT   = "left"
KEY_RIGHT  = "right"

# ─────────────────────────────────────────
# UI
# ─────────────────────────────────────────
CALIBRATION_SECONDS = 3