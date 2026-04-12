import sys
import os
import time

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from core.gesture_engine import GestureEngine
from utils.calibrator import Calibrator
from core.detector import PoseLandmarks
from dataclasses import dataclass

# Simular Landmark para MediaPipe
@dataclass
class MockLandmark:
    x: float
    y: float
    z: float = 0.0
    visibility: float = 1.0

def create_mock_pose(y_offset=0.0, x_offset=0.0):
    # Crear arreglo de 33 elementos dummy
    lm_list = [MockLandmark(x=0.5, y=0.5) for _ in range(33)]
    # Set hombros (11, 12)
    lm_list[11] = MockLandmark(x=0.4 + x_offset, y=0.3 + y_offset)
    lm_list[12] = MockLandmark(x=0.6 + x_offset, y=0.3 + y_offset)
    # Set caderas (23, 24)
    lm_list[23] = MockLandmark(x=0.45 + x_offset, y=0.6 + y_offset)
    lm_list[24] = MockLandmark(x=0.55 + x_offset, y=0.6 + y_offset)
    
    return PoseLandmarks(landmarks=lm_list, confidence=0.9, raw_frame=None)

def test_mock_logic():
    print("Inicializando Motor Lógico en Simulación...")
    engine = GestureEngine()
    calibrator = Calibrator(engine)
    
    print("=== START CALIBRACIÓN (3 segundos simulados) ===")
    calibrator.start()
    
    # Simular paso del tiempo y frames por 3.1 segundos (reposo)
    start_time = time.time()
    while time.time() - start_time < 3.2:
        pose = create_mock_pose(y_offset=0.0, x_offset=0.0) # Reposo
        calibrator.feed(pose.landmarks)
        time.sleep(0.1)
        
    print(f"Estado calibrador: done={calibrator.is_done}, baseline_y={engine._baseline_y:.3f}, baseline_x={engine._baseline_x:.3f}")
    
    if not calibrator.is_done or engine._baseline_y is None:
        print("ERROR: Calibrador falló la inicialización del baseline")
        return

    # Escenarios de prueba
    escenarios = [
        {"nombre": "JUMP",   "y_off": -0.15, "x_off":  0.00, "esperado": "JUMP"},
        {"nombre": "REPOSO", "y_off":  0.00, "x_off":  0.00, "esperado": "NONE"},
        {"nombre": "DUCK",   "y_off":  0.10, "x_off":  0.00, "esperado": "DUCK"},
        {"nombre": "REPOSO", "y_off":  0.00, "x_off":  0.00, "esperado": "NONE"},
        {"nombre": "LEFT",   "y_off":  0.00, "x_off": -0.15, "esperado": "LEFT"},
        {"nombre": "RIGHT",  "y_off":  0.00, "x_off":  0.15, "esperado": "RIGHT"},
    ]
    
    print("\n=== START TEST DE INTENCIONES ===")
    for esc in escenarios:
        pose = create_mock_pose(y_offset=esc["y_off"], x_offset=esc["x_off"])
        state = engine.evaluate(pose)
        
        # Simulamos cooldown durmiendo el hilo (0.4s) ya que GESTURE_COOLDOWN_MS = 300
        time.sleep(0.4) 
        
        exito = state.action == esc["esperado"]
        marca = "OK" if exito else "FAIL"
        print(f"[{marca}] Detecto: {state.action:5s} | Se esperaba: {esc['esperado']:5s} | Debug: {state.debug_info}")

if __name__ == "__main__":
    test_mock_logic()
