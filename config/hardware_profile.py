"""
Detecta hardware y ajusta MODEL_COMPLEXITY automáticamente.
Evita que el usuario configure esto manualmente.
"""
import subprocess, sys
import config.settings as settings

def detect_and_configure():
    gpu_available = _check_nvidia_gpu()
    if gpu_available:
        settings.MODEL_COMPLEXITY = 1   # Balanced para MediaPipe (Maxine se integra en Fase 6)
        print("[HW] NVIDIA GPU detectada -> Modo Balanceado (Complexity=1)")
    else:
        settings.MODEL_COMPLEXITY = 0   # Lite para CPU
        print("[HW] Solo CPU detectada -> Modo Lite (Complexity=0)")

def _check_nvidia_gpu() -> bool:
    try:
        result = subprocess.run(
            ["nvidia-smi", "--query-gpu=name", "--format=csv,noheader"],
            capture_output=True, text=True, timeout=3
        )
        return result.returncode == 0 and len(result.stdout.strip()) > 0
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return False