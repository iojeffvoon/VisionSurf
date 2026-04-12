import sys
import os
import time
import cv2

# Agregamos la ruta principal para que utils, config y core se puedan importar
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config.hardware_profile import detect_and_configure
detect_and_configure()

from utils.camera import Camera
from core.detector import PoseDetector
from core.gesture_engine import GestureEngine
from utils.calibrator import Calibrator

def test_logic_realtime():
    print("=== TEST DE LOGICA EN TIEMPO REAL ===")
    print("Este script validara la Fase 3 con tu camara.")
    print("Instrucciones:")
    print("1. Parate derecho frente a la camara al iniciar.")
    print("2. Espera 3 segundos de calibracion.")
    print("3. Realiza movimientos (saltar, agacharte, moverte a los lados).")
    print("4. Mira la consola para ver las detecciones.")
    print("------------------------------------------------")
    
    try:
        cam = Camera()
        detector = PoseDetector()
        engine = GestureEngine()
        calibrator = Calibrator(engine)
    except Exception as e:
        print(f"Error: {e}")
        return

    calibrator.start()
    print("[INFO] Calibracion iniciada. Mantente quieto...")

    try:
        while True:
            raw_frame = cam.read()
            if raw_frame is None:
                continue
            
            pose_data = detector.process(raw_frame)
            calibrator.feed(pose_data.landmarks)
            
            if calibrator.is_done:
                state = engine.evaluate(pose_data)
                if state.action != "NONE":
                    # Imprimir solo cuando hay accion detectada
                    print(f">> GESTO DETECTADO: {state.action} (Confianza: {state.confidence:.2f})")
                
                # Opcional: mostrar imagen con landmarks para feedback visual
                # Descomenta las siguientes lineas si tienes entorno GUI
                # cv2.imshow("VisionSurf Debug", raw_frame.image)
                # if cv2.waitKey(1) & 0xFF == ord('q'): break
            else:
                progress = calibrator.progress * 100
                if int(progress) % 25 == 0:
                    print(f"Calibrando: {progress:.0f}%")
            
            # Limite de tiempo para el test (ej. 30 segundos)
            # if time.time() - start_time > 30: break

    except KeyboardInterrupt:
        print("\n[INFO] Test detenido por el usuario.")
    
    finally:
        cam.release()
        detector.close()
        cv2.destroyAllWindows()
        print("Sistemas cerrados.")

if __name__ == "__main__":
    test_logic_realtime()
