import cv2
import time
import os
import sys

# Asegurar que se puedan importar los módulos locales
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils.camera import Camera
from core.detector import create_pose_detector
from core.gesture_engine import GestureEngine
from config.hardware_profile import detect_and_configure

def test_zones():
    print("=== TEST DE ZONAS Y EDGE-TRIGGER ===")
    
    mode = detect_and_configure()
    camera = Camera()
    detector = create_pose_detector(mode)
    engine = GestureEngine()
    
    print("[INFO] Calibrando (quédate quieto)...")
    # Capturar unos frames para calibrar automáticamente el centro
    samples = []
    for _ in range(30):
        raw = camera.read()
        if raw:
            pose = detector.process(raw)
            if pose.landmarks:
                samples.append(pose.landmarks)
        time.sleep(0.05)
    
    if samples:
        engine.set_baseline(samples[-1])
        print("[OK] Calibración lista.")
    else:
        print("[ERROR] No se detectó pose para calibrar.")
        return

    print("\n[INSTRUCCIONES]")
    print("- Muévete a los lados para entrar en zonas LEFT/RIGHT.")
    print("- Quédate en una zona: la acción debe dispararse SOLO UNA VEZ.")
    print("- Salta o agáchate: la acción no debe repetirse en bucle.")
    print("- Presiona 'q' para salir.\n")

    try:
        while True:
            raw = camera.read()
            if not raw:
                continue
                
            pose = detector.process(raw)
            gesture = engine.evaluate(pose)
            
            # Mostrar feedback en consola solo cuando hay acción relevante
            if gesture.action != "NONE":
                print(f"[{time.strftime('%H:%M:%S')}] ACCIÓN: {gesture.action:7} | Zona: {gesture.debug_info.get('zone'):7}")
            
            # Overlay visual simple
            frame = raw.image
            cv2.putText(frame, f"Zona: {gesture.debug_info.get('zone')}", (50, 50), 
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
            cv2.putText(frame, f"Accion: {gesture.action}", (50, 90), 
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            cv2.imshow("Test de Zonas", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
                
    finally:
        camera.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    test_zones()
