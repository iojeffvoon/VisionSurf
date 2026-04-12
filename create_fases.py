import os

fases = {
    "fase1_setup": """# Fase 1: Setup & Captura
## Objetivo
Establecer el entorno base y asegurar la captura de video optimizada, minimizando el lag.

## Tareas Detalladas
1. **Entorno Virtual (venv)**: Asegurar el uso de Python 3.11 para máxima compatibilidad con MediaPipe.
2. **Dependencias**: Instalar `opencv-python`, `mediapipe`, `pyautogui`, `customtkinter` y `numpy`.
3. **Módulo de Cámara (`utils/camera.py`)**:
   - Implementar wrapper robusto para `cv2.VideoCapture`.
   - Limitar el buffer de frames `cv2.CAP_PROP_BUFFERSIZE` a 1 (crítico para anti-lag).
   - Generar objeto `RawFrame` estandarizado como salida.
4. **Perfil de Hardware (`config/hardware_profile.py`)**:
   - Detectar CPU vs GPU (Nvidia) de forma silente usando `subprocess`.
   - Asignar configuración de IA (`MODEL_COMPLEXITY`) según capacidades de hardware.

## Criterios de Aceptación
- Un script de test logra abrir la cámara sin lag ni delay visible.
- El objeto de cámara descarta frames viejos correctamente.
""",
    "fase2_inferencia": """# Fase 2: Inferencia MediaPipe
## Objetivo
Procesar los frames de la cámara y extraer los vectores espaciales (landmarks) del usuario con alta precisión.

## Tareas Detalladas
1. **Detector (`core/detector.py`)**:
   - Inicializar `mp.solutions.pose.Pose` usando los perfiles de hardware detectados en Fase 1.
   - Activar `smooth_landmarks=True` para evitar jitter nervioso de puntos.
2. **Procesamiento de Frame**:
   - Convertir BGR a RGB y aplicar inferencia.
   - Generar el objeto estructurado `PoseLandmarks`.
3. **Módulo Matemático (`utils/helpers.py`)**:
   - Extraer y limpiar centroides de interés: Hombros (11, 12) y Caderas (23, 24).
   - Funciones trigonométricas auxiliares de ángulos.

## Criterios de Aceptación
- Obtención exitosa de lista de landmarks sin crasheos si el usuario sale de foco.
- Superposición visual (preview) con FPS estable superior a 24fps.
""",
    "fase3_logica": """# Fase 3: Lógica de Gestos
## Objetivo
Convertir las posturas crudas proveídas por MediaPipe en intenciones de movimiento filtradas e inteligentes.

## Tareas Detalladas
1. **Estabilización / Calibración (`utils/calibrator.py`)**:
   - Leer posturas durante 3 segundos de reposo para extraer un `baseline` (posición natural del jugador).
   - Ignorar movimientos falsos al usar promedios matemáticos robustos.
2. **Motor de Decisiones (`core/gesture_engine.py`)**:
   - Recibir landmarks e interceptarlos con el `baseline`.
   - Evaluar los offsets: ΔY (Saltar/Agacharse) y ΔX (Derecha/Izquierda).
   - Usar `JUMP_THRESHOLD`, `DUCK_THRESHOLD`, y `LEAN_THRESHOLD`.
3. **Cooldowns Anti-Spam**:
   - Aplicar temporizador de `GESTURE_COOLDOWN_MS`.
   - Bloquear entradas simultáneas que confundirían al juego.

## Criterios de Aceptación
- Evaluación precisa de las posturas con salidas controladas como `JUMP`, `DUCK`, `LEFT`, `RIGHT`.
- Los logs muestran el reconocimiento preciso de las intenciones sin que se disparen múltiples eventos por error humano o temblor.
""",
    "fase4_control": """# Fase 4: Control del Juego
## Objetivo
Traducir los estados detectados por el motor de gestos en pulsaciones reales de teclas para el navegador web.

## Tareas Detalladas
1. **Controlador (`core/controller.py`)**:
   - Inicializar y aplicar mapa de teclas a la librería de control emulado (ej: `pyautogui` o `pynput`).
   - Mapear las acciones: `JUMP` -> ↑, `DUCK` -> ↓, `LEFT` -> ←, `RIGHT` -> →.
2. **Mecanismo de Seguridad**:
   - Implementar el FAILSAFE de emergencia para evitar bloqueos del sistema (ratón a la esquina superior aborta el script).
3. **Ajuste Fino**:
   - Validar tiempos de respuesta.
   - Ajustar el timing del control de teclas si es necesario basado en logs de reacción.

## Criterios de Aceptación
- Gestos se mapean perfectamente en movimientos reales en el simulador (Subway Surfers).
- Actuación segura, permite detener el software al instante por razones de usabilidad.
""",
    "fase5_ui": """# Fase 5: UI y Lanzador
## Objetivo
Crear un punto de entrada amigable (lanzador bat) y un dashboard (GUI) intuitivo.

## Tareas Detalladas
1. **Dashboard en CustomTkinter (`ui/dashboard.py`)**:
   - Crear hilos de ejecución paralelos para evitar cuello de botella entre cámara UI y Lógica/Control.
   - Renderizar barra de proceso de calibración y FPS en tiempo real.
   - Mostrar cámara previsualizando el trackeo activo.
2. **Sistema de Inicialización (`main.py`)**:
   - Enlazar la ejecución en una única tubería (pipeline).
   - Administrar limpiezas y cierres correctos de todos los periféricos si un módulo crashea.
3. **Lanzador por Lotes (`VisionSurf.bat`)**:
   - Verificar dependencias y compilar autoinstalaciones transparentes para el usuario final.

## Criterios de Aceptación
- Posibilidad de levantar el juego desde 0 hasta modo "Listo" corriendo el bat con cero conocimiento técnico previo.
- La ventana CustomTkinter no se congela por culpa de OpenCV.
""",
    "fase6_optimizacion": """# Fase 6: Optimización Pro GPU (Futuro)
## Objetivo
Incrementar eficiencia para equipos High-End y refinar latencias en los equipos que posean Tensor Cores.

## Tareas Detalladas
1. **Nvidia Maxine AR SDK Branch**:
   - Evaluación y porteo de landmarks de MediaPipe a Nvidia AI.
   - Construir wrapper optimizado si el perfil de equipo levanta tarjeta RTX.
2. **Benchmark & Métricas**:
   - Registrar la reducción del consumo CPU pasándolo al GPU offload.
   - Estabilizar al máximo los FPS (> 60FPS) en seguimiento constante.

## Criterios de Aceptación
- Documentación y test comparativos de hardware demostrando ventaja sobre la opción básica.
""",
    "fase7_release": """# Fase 7: README y Release
## Objetivo
Generar documentación madura y versionar para distribución libre (MIT).

## Tareas Detalladas
1. **Material Visual (`media/`)**:
   - Exportar demostraciones visuales (GIFs) del funcionamiento real.
2. **Instrucciones en Lenguaje Claro (`README.md`)**:
   - Sintetizar instalación, reglas de arquitectura y pasos de uso base.
3. **Release Github**:
   - Etiquetar `v1.0.0` y consolidar distribución.

## Criterios de Aceptación
- Archivo README impecable y validado por revisiones de legibilidad.
- Ready to go.
"""
}

# Write files
for name, content in fases.items():
    with open(os.path.join('docs', 'fases', f"{name}.md"), 'w', encoding='utf-8') as f:
        f.write(content)

print("Documentos de fases creados.")
