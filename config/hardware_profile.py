"""
Detecta hardware y ajusta MODEL_COMPLEXITY automáticamente.
Evita que el usuario configure esto manualmente.
"""
import subprocess, sys, os
import config.settings as settings

def detect_and_configure():
    gpu_available = _check_nvidia_gpu()
    cuda_available = _check_cuda_active()
    
    if gpu_available and cuda_available:
        settings.MODEL_COMPLEXITY = 1   # Balanced para MediaPipe
        print("[HW] NVIDIA GPU + CUDA Detectados -> Preparado para Modo Pro")
        return "PRO"
    elif gpu_available:
        settings.MODEL_COMPLEXITY = 1
        print("[HW] NVIDIA GPU Detectada (Sin CUDA activo) -> Modo Balanceado")
        return "LITE"
    else:
        settings.MODEL_COMPLEXITY = 0
        print("[HW] Solo CPU detectada -> Modo Lite")
        return "LITE"

def _check_nvidia_gpu() -> bool:
    try:
        result = subprocess.run(
            ["nvidia-smi", "--query-gpu=name", "--format=csv,noheader"],
            capture_output=True, text=True, timeout=3
        )
        return result.returncode == 0 and len(result.stdout.strip()) > 0
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return False

def _check_cuda_active() -> bool:
    """Verifica si el NVCC o las librerías de CUDA son visibles en el sistema."""
    try:
        # Intentar ejecutar nvcc
        result = subprocess.run(["nvcc", "--version"], capture_output=True, timeout=3)
        if result.returncode == 0:
            return True
    except (FileNotFoundError, PermissionError):
        pass
    
    # Alternativa: verificar variables de entorno comunes de CUDA
    return "CUDA_PATH" in os.environ or "CUDA_HOME" in os.environ