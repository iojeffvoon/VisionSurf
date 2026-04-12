@echo off
title 🏃 VisionSurf - Subway Surfers Motion Control
color 0A
cls

echo.
echo  ╔══════════════════════════════════════════╗
echo  ║   🏃 VisionSurf — Motion Controller     ║
echo  ║   Subway Surfers Web Edition             ║
echo  ╚══════════════════════════════════════════╝
echo.

REM ──────────────────────────────────────────────
REM  PASO 1: Verificar que Python está instalado
REM ──────────────────────────────────────────────
python --version >nul 2>&1
if errorlevel 1 (
    echo  [ERROR] Python no encontrado.
    echo  Descargalo en: https://www.python.org/downloads/
    echo  Asegurate de marcar "Add Python to PATH" al instalar.
    pause
    exit /b 1
)

REM ──────────────────────────────────────────────
REM  PASO 2: Verificar / crear entorno virtual (Soporte Py 3.11)
REM ──────────────────────────────────────────────
if not exist ".venv\Scripts\activate.bat" (
    echo  [SETUP] Creando entorno virtual por primera vez...
    REM Intentar usar Python 3.11 por compatibilidad óptima con MediaPipe
    py -3.11 -m venv .venv >nul 2>&1
    if errorlevel 1 (
        echo  [INFO] Python 3.11 no encontrado usando el lanzador 'py'. Intentando con 'python' por defecto...
        python -m venv .venv
    ) else (
        echo  [INFO] Entorno virtual creado con Python 3.11 exitosamente.
    )

    echo  [SETUP] Instalando dependencias ^(esto toma 1-3 minutos^)...
    call .venv\Scripts\activate.bat
    pip install -r requirements.txt --quiet
    echo  [SETUP] ✅ Instalación completada.
) else (
    call .venv\Scripts\activate.bat
)

REM ──────────────────────────────────────────────
REM  PASO 3: Abrir Subway Surfers en el navegador
REM ──────────────────────────────────────────────
echo.
echo  [INFO] Abriendo Subway Surfers en el navegador...
start "" "https://subway-surfers.gg/"
timeout /t 3 /nobreak >nul

REM ──────────────────────────────────────────────
REM  PASO 4: Instrucciones para el usuario
REM ──────────────────────────────────────────────
echo.
echo  ╔══════════════════════════════════════════╗
echo  ║  INSTRUCCIONES:                          ║
echo  ║                                          ║
echo  ║  1. Pon el juego en la MITAD DERECHA     ║
echo  ║     de tu pantalla.                      ║
echo  ║                                          ║
echo  ║  2. VisionSurf se abrirá en la MITAD     ║
echo  ║     IZQUIERDA automáticamente.           ║
echo  ║                                          ║
echo  ║  3. Párate DERECHO frente a la cámara   ║
echo  ║     durante la calibración (3 seg).      ║
echo  ║                                          ║
echo  ║  4. ¡Muévete y juega!                   ║
echo  ║                                          ║
echo  ║  EMERGENCIA: Mueve el mouse a la         ║
echo  ║  ESQUINA SUPERIOR IZQUIERDA para parar. ║
echo  ╚══════════════════════════════════════════╝
echo.
pause

REM ──────────────────────────────────────────────
REM  PASO 5: Lanzar VisionSurf
REM ──────────────────────────────────────────────
echo  [INFO] Iniciando VisionSurf...
python main.py

REM ──────────────────────────────────────────────
REM  PASO 6: Al cerrar
REM ──────────────────────────────────────────────
echo.
echo  [INFO] VisionSurf cerrado. ¡Gracias por jugar!
pause
