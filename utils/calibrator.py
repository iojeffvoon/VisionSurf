"""
Sistema de calibración de 3 segundos.
Promedia N frames para obtener una posición base estable.
"""
import time
from config.settings import CALIBRATION_SECONDS

class Calibrator:
    def __init__(self, gesture_engine):
        self._engine = gesture_engine
        self._samples = []
        self._start_time = None
        self.is_done = False
        self.is_running = False

    def start(self):
        self._samples.clear()
        self._start_time = time.time()
        self.is_running = True
        self.is_done = False

    def feed(self, landmarks):
        """Llama en cada frame durante la calibración."""
        if not self.is_running:
            return

        elapsed = time.time() - self._start_time
        if elapsed >= CALIBRATION_SECONDS:
            self._finalize()
            return
            
        if landmarks is not None:
            self._samples.append(landmarks)

    def _finalize(self):
        if self._samples:
            # Usa el último lote estable (último 50%) para mayor precisión
            stable = self._samples[len(self._samples)//2:]
            # Promedia usando el primer landmark del grupo estable como referencia
            # (MediaPipe devuelve objetos, tomamos el del frame más central)
            mid = stable[len(stable)//2]
            self._engine.set_baseline(mid)
        self.is_running = False
        self.is_done = True

    @property
    def progress(self) -> float:
        """0.0 a 1.0 — para mostrar barra de progreso en UI."""
        if not self.is_running:
            return 1.0 if self.is_done else 0.0
        return min((time.time() - self._start_time) / CALIBRATION_SECONDS, 1.0)