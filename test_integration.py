import sys
import os
import time
import cv2
import pyautogui

# Agregamos la ruta principal para que utils, config y core se puedan importar
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config.hardware_profile import detect_and_configure
detect_and_configure()

from utils.camera import Camera
from core.detector import PoseDetector
from core.gesture_engine import GestureEngine
from core.controller import GameController
from utils.calibrator import Calibrator

def main():
    print("=== TEST DE INTEGRACION TOTAL ===")
    print("Iniciando tubería: Cámara -> IA -> Lógica -> Control")
    print("------------------------------------------------")
    
    try:
        camera = Camera()
        detector = PoseDetector()
        engine = GestureEngine()
        controller = GameController()
        calib = Calibrator(engine)
    except Exception as e:
        print(f"Error de inicialización: {e}")
        return

    print("[INFO] Calibración automática: Mantente derecho frente a la cámara (3s)...")
    calib.start()

    try:
        while True:
            raw = camera.read()
            if raw is None:
                continue

            pose = detector.process(raw)
            calib.feed(pose.landmarks)
            
            if calib.is_done:
                gesture = engine.evaluate(pose)
                if gesture.action != "NONE":
                    print(f"[*] ACCION: {gesture.action} (Ejecutando tecla...)")
                    controller.execute(gesture)
                
                # Feedback visual opcional en terminal
                # if frames_count % 30 == 0: print("Sistemas activos...")
            else:
                progress = calib.progress * 100
                if int(progress * 10) % 250 == 0:
                    print(f"Calibrando: {progress:.0f}%")

    except KeyboardInterrupt:
        print("\n[INFO] Ejecución detenida por el usuario.")
    except pyautogui.FailSafeException:
        print("\n[ALERTA] FAILSAFE ACTIVADO: Ratón movido a la esquina. Deteniendo...")
    finally:
        camera.release()
        detector.close()
        print("Sistemas cerrados exitosamente.")

if __name__ == "__main__":
    main()
