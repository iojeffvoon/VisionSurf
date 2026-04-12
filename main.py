"""
Punto de entrada de VisionSurf.
Responsabilidades:
  1. Inicializar todas las capas.
  2. Lanzar el loop principal.
  3. Garantizar cleanup al salir (cámara, MediaPipe, ventana).
"""
from config.hardware_profile import detect_and_configure
detect_and_configure()   # ← Debe ir antes de importar detector

from utils.camera import Camera
from utils.calibrator import Calibrator
from core.detector import PoseDetector
from core.gesture_engine import GestureEngine
from core.controller import GameController
from ui.dashboard import Dashboard

def main():
    camera   = Camera()
    detector = PoseDetector()
    engine   = GestureEngine()
    ctrl     = GameController()
    calib    = Calibrator(engine)
    ui       = Dashboard(calibrator=calib)

    calib.start()  # Inicia calibración automáticamente al abrir

    try:
        while ui.is_open():
            raw = camera.read()
            if raw is None:
                continue

            pose    = detector.process(raw)
            calib.feed(pose.landmarks)            # Alimenta calibrador si está activo
            gesture = engine.evaluate(pose)
            ctrl.execute(gesture)
            ui.update(raw.image, pose, gesture, calib)

    finally:
        camera.release()
        detector.close()
        ui.destroy()

if __name__ == "__main__":
    main()