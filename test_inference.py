import sys
import os
import cv2
import time
import mediapipe as mp

# Agregamos la ruta principal para que utils, config y core se puedan importar
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config.hardware_profile import detect_and_configure
detect_and_configure()

from utils.camera import Camera
from core.detector import PoseDetector

def test_inference():
    print("Inicializando cámara y motor de inferencia...")
    try:
        cam = Camera()
        detector = PoseDetector()
    except Exception as e:
        print(f"Error en inicialización: {e}")
        return

    mp_drawing = mp.solutions.drawing_utils
    mp_pose = mp.solutions.pose
    
    print("Sistemas en línea. Evaluando frames por 5 segundos...")
    
    frames_count = 0
    start_time = time.time()
    last_eval_time = start_time
    
    while True:
        raw_frame = cam.read()
        if raw_frame is None:
            break
            
        pose_data = detector.process(raw_frame)
        
        # Test visual superposición:
        # Se dibuja sobre la copia BGR original de visualización
        display_img = raw_frame.image.copy()
        
        if pose_data.landmarks:
            # Recreamos la estructura de mediapipe para usar drawing_utils
            # ya que nosotros extraemos la lista limpia pero drawing_utils pide el container
            from mediapipe.framework.formats import landmark_pb2
            landmark_list = landmark_pb2.NormalizedLandmarkList()
            landmark_list.landmark.extend([
                landmark_pb2.NormalizedLandmark(x=lm.x, y=lm.y, z=lm.z, visibility=lm.visibility) 
                for lm in pose_data.landmarks
            ])
            
            mp_drawing.draw_landmarks(
                display_img,
                landmark_list,
                mp_pose.POSE_CONNECTIONS,
                mp_drawing.DrawingSpec(color=(0,255,0), thickness=2, circle_radius=2),
                mp_drawing.DrawingSpec(color=(0,0,255), thickness=2, circle_radius=2)
            )
        
        frames_count += 1
        
        # Guardaremos el último frame procesado para que conste la superposición visual
        if time.time() - start_time >= 5.0:
            cv2.imwrite("media/test_preview.jpg", display_img)
            break

    end_time = time.time()
    
    cam.release()
    detector.close()
    
    duration = end_time - start_time
    fps = frames_count / duration if duration > 0 else 0
    
    print("-" * 30)
    print("Test de Inferencia Finalizado.")
    print(f"Frames procesados: {frames_count}")
    print(f"Duración: {duration:.2f}s")
    print(f"FPS Promedio: {fps:.2f}")
    
    if fps >= 24:
        print("[EXITO] FPS de simulación superior a 24. El pipeline IA + Cámara es estable.")
    else:
        print("[ADVERTENCIA] FPS por debajo de 24.")

    print("Preview visual exportado a: media/test_preview.jpg")

if __name__ == "__main__":
    test_inference()
