"""
Punto de entrada principal de VisionSurf.
Orquesta el flujo: Cámara -> Procesamiento (Thread) -> UI (Main Thread).
"""
import threading
import time
import cv2
import mediapipe as mp

# Acceso seguro a soluciones (evita ModuleNotFoundError en algunas versiones)
mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils

from config.hardware_profile import detect_and_configure
MODE = detect_and_configure()

from utils.camera import Camera
from utils.calibrator import Calibrator
from utils.helpers import shoulder_center_y, hip_center_x
from utils.draw_hud import draw_hud
from core.detector import create_pose_detector
from core.gesture_engine import GestureEngine
from core.controller import GameController
from ui.dashboard import Dashboard

class VisionSurfApp:
    def __init__(self):
        # 1. Inicializar Motores
        self.camera = Camera()
        self.detector = create_pose_detector(MODE)
        self.engine = GestureEngine()
        self.controller = GameController()
        self.calibrator = Calibrator(self.engine)
        
        # 2. Inicializar Interfaz
        self.ui = Dashboard(self.calibrator)
        
        self._running = True
        self._mp_drawing = mp.solutions.drawing_utils
        self._mp_pose = mp.solutions.pose
        
        # 3. Iniciar Calibración inicial
        self.calibrator.start()

    def processing_loop(self):
        """Loop de IA ejecutándose en un hilo de fondo."""
        print("[Core] Hilo de procesamiento iniciado.")
        last_time = time.time()
        
        while self.ui.is_open():
            start_frame_time = time.time()
            
            # A. Captura
            raw = self.camera.read()
            if raw is None:
                continue
            
            # B. Inferencia
            pose = self.detector.process(raw)
            
            # C. Lógica (Calibración / Gestos)
            self.calibrator.feed(pose.landmarks)
            gesture = self.engine.evaluate(pose)
            
            # D. Control
            if self.calibrator.is_done:
                self.controller.execute(gesture)
            
            # E. Preparar Visualización (Drawing)
            display_frame = raw.image.copy()
            
            # HUD Visual
            hip_x_val = hip_center_x(pose.landmarks) if pose.landmarks else 0.5
            shoulder_y_val = shoulder_center_y(pose.landmarks) if pose.landmarks else 0.5
            
            display_frame = draw_hud(
                frame          = display_frame,
                current_zone   = gesture.debug_info.get("zone", "CENTER"),
                current_action = gesture.action,
                baseline_y     = self.engine._baseline_y,
                hip_x          = hip_x_val,
                shoulder_y     = shoulder_y_val,
            )

            # Capa opcional: Landmarks (Solo si necesitas debug extra)
            # if pose.landmarks:
            #     self._draw_overlay(display_frame, pose, gesture)
            
            # F. Calcular FPS y enviar a UI
            curr_time = time.time()
            fps = 1.0 / (curr_time - last_time) if (curr_time - last_time) > 0 else 0
            last_time = curr_time
            
            self.ui.update_data(
                image=display_frame,
                action=gesture.action if self.calibrator.is_done else "CALIBRANDO...",
                fps=fps,
                confidence=pose.confidence,
                calib_progress=self.calibrator.progress
            )
            
            # Control de velocidad del hilo
            elapsed = time.time() - start_frame_time
            sleep_time = max(1./40 - elapsed, 0) # Cap a 40 FPS para no saturar
            if sleep_time > 0:
                time.sleep(sleep_time)

    def _draw_overlay(self, frame, pose, gesture):
        # Dibujar Landmarks
        from mediapipe.framework.formats import landmark_pb2
        landmark_list = landmark_pb2.NormalizedLandmarkList()
        landmark_list.landmark.extend([
            landmark_pb2.NormalizedLandmark(x=lm.x, y=lm.y, z=lm.z, visibility=lm.visibility) 
            for lm in pose.landmarks
        ])
        
        # Conexiones en verde si detecta acción, sino blanco/azul
        color = (0, 255, 0) if gesture.action != "NONE" else (245, 117, 66)
        
        self._mp_drawing.draw_landmarks(
            frame,
            landmark_list,
            self._mp_pose.POSE_CONNECTIONS,
            self._mp_drawing.DrawingSpec(color=(245,66,230), thickness=2, circle_radius=2),
            self._mp_drawing.DrawingSpec(color=color, thickness=2, circle_radius=2)
        )

    def run(self):
        # Lanzar procesamiento en hilo separado
        proc_thread = threading.Thread(target=self.processing_loop, daemon=True)
        proc_thread.start()
        
        # Ejecutar UI en el hilo principal
        try:
            self.ui.mainloop()
        finally:
            self.cleanup()

    def cleanup(self):
        print("[Main] Cerrando VisionSurf...")
        self.camera.release()
        self.detector.close()
        # El hilo daemon morirá con el proceso

if __name__ == "__main__":
    app = VisionSurfApp()
    app.run()