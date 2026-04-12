# 🏃 VisionSurf — Subway Surfers Motion Controller

> ¡Deja de usar el teclado y empieza a correr! Controla Subway Surfers Web mediante visión artificial y movimiento corporal en tiempo real.

![VisionSurf Demo](https://img.shields.io/badge/Vision-Artificial-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-v1.0.0-blue?style=for-the-badge)
![NVIDIA RTX](https://img.shields.io/badge/NVIDIA-RTX_Optimized-76B900?logo=nvidia&style=for-the-badge)

VisionSurf es un controlador basado en IA diseñado específicamente para `subway-surfers.gg`. Utiliza MediaPipe y el GPU de tu PC para detectar tus movimientos (saltos, agachados e inclinaciones) y convertirlos en pulsaciones de teclas instantáneas.

---

## 🚀 Instalación Rápida (Windows)

1.  **Clona este repositorio** o descarga el ZIP.
2.  **Asegúrate de tener Python 3.10+** instalado.
3.  **Haz doble clic en `VisionSurf.bat`**.
    *   *El script creará automáticamente el entorno virtual e instalará las dependencias por ti.*

---

## 🎮 Cómo Jugar

1.  Al iniciar el `.bat`, se abrirá el juego en tu navegador.
2.  Pon la ventana del juego en una mitad de tu pantalla y el **Dashboard de VisionSurf** en la otra.
3.  **Calibración**: Párate derecho frente a la cámara. Verás una barra de progreso; mantente quieto hasta que llegue al 100%.
4.  **Movimientos**:
    *   **Saltar (↑)**: Salta físicamente o levanta los brazos.
    *   **Agacharse (↓)**: Haz una sentadilla rápida.
    *   **Izquierda/Derecha (←/→)**: Inclina tu torso hacia los lados.

---

## 🛠️ Arquitectura

VisionSurf está construido de forma modular para garantizar la menor latencia posible:

-   **Capa de Adquisición**: OpenCV optimizado con buffer zero-lag.
-   **Capa de Inferencia**: MediaPipe Pose con soporte para **NVIDIA CUDA** (Modo Pro).
-   **Capa de Lógica**: Motor de gestos vectorial con sistema de cooldown anti-spam.
-   **Capa de UI**: Interfaz moderna construida con CustomTkinter.

---

## ⚡ Modos Lite vs Pro

VisionSurf detecta tu hardware automáticamente:
-   **Modo Lite/Balanced**: Utiliza MediaPipe optimizado para CPU/GPU estándar.
-   **Modo Pro**: Detecta si tienes una NVIDIA RTX con drivers CUDA/cuDNN instalados para activar la arquitectura acelerada por Tensor Cores (Fase experimental).

---

## 🔒 Seguridad (Failsafe)

Si necesitas detener el control inmediatamente por cualquier motivo, simplemente **mueve el puntero del ratón a la esquina superior izquierda** de tu pantalla. El programa se abortará de inmediato.

---

## 📜 Licencia

Desarrollado bajo licencia MIT. ¡Siéntete libre de colaborar!

---

*VisionSurf — Desarrollado con Python · MediaPipe · OpenCV · CustomTkinter*
