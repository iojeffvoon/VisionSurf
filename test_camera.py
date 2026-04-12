import sys
import os

# Agregamos la ruta principal para que utils y config se puedan importar
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils.camera import Camera
import cv2
import time

def test_camera():
    print("Inicializando cámara...")
    try:
        cam = Camera()
    except Exception as e:
        print(f"Error al inicializar cámara: {e}")
        return

    print("Cámara inicializada. Este script leerá la cámara por 5 segundos para medir FPS.")
    frames_count = 0
    start_time = time.time()
    
    while True:
        raw_frame = cam.read()
        if raw_frame is None:
            print("No se pudo leer el frame.")
            break
            
        frames_count += 1
        
        # Test limit time
        if time.time() - start_time >= 5.0:
            break

    end_time = time.time()
    cam.release()
    cv2.destroyAllWindows()
    
    duration = end_time - start_time
    fps = frames_count / duration if duration > 0 else 0
    
    print("-" * 30)
    print("Test finalizado.")
    print(f"Frames procesados: {frames_count}")
    print(f"Duración: {duration:.2f}s")
    print(f"FPS Promedio: {fps:.2f}")
    if fps > 20:
        print("[EXITO] La captura de video está optimizada y descartando lecturas antiguas eficientemente.")
    else:
        print("[ADVERTENCIA] FPS por debajo de 20. El setup de buffer limit = 1 puede no estar reflejándose en FPS alto si la cámara es muy lenta o las conversiones de color tardan demasiado.")

if __name__ == "__main__":
    test_camera()
