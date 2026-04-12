import time
import numpy as np
import cv2
import os
import sys

# Agregamos la ruta principal para que utils, config y core se puedan importar
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from core.detector import create_pose_detector, RawFrame
from config.hardware_profile import detect_and_configure

def run_benchmark(iterations=50):
    print("=== VISION SURF FINAL BENCHMARK v1.0.0 ===")
    
    mode = detect_and_configure()
    print(f"Modo Detectado: {mode}")
    
    # Crear un frame dummy para el benchmark
    dummy_img = np.zeros((480, 640, 3), dtype=np.uint8)
    raw_frame = RawFrame(
        image=dummy_img,
        image_rgb=cv2.cvtColor(dummy_img, cv2.COLOR_BGR2RGB),
        timestamp=time.time(),
        frame_id=0
    )
    
    detector = create_pose_detector(mode)
    latencies = []
    
    # Calentamiento (Warm-up)
    print("[1/2] Calentando motor...")
    for _ in range(5):
        detector.process(raw_frame)
        
    print(f"[2/2] Ejecutando {iterations} iteraciones de inferencia...")
    for i in range(iterations):
        start = time.perf_counter()
        detector.process(raw_frame)
        end = time.perf_counter()
        latencies.append((end - start) * 1000) # ms
        
        if (i+1) % 10 == 0:
            print(f"  Progreso: {i+1}/{iterations}...")

    detector.close()
    
    avg_latency = np.mean(latencies)
    p95_latency = np.percentile(latencies, 95)
    fps_equiv = 1000 / avg_latency
    
    print("-" * 30)
    print(f"RESULTADOS FINALES ({mode}):")
    print(f"Latencia Promedio: {avg_latency:.2f} ms")
    print(f"Latencia P95:      {p95_latency:.2f} ms")
    print(f"FPS Máximo Estimado: {fps_equiv:.2f}")
    print("-" * 30)

if __name__ == "__main__":
    run_benchmark()
