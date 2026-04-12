"""
Capa de Ejecución.
Recibe GestureState y presiona la tecla correspondiente.
NUNCA hace cálculos de gestos. NUNCA accede a la cámara.
"""
import pyautogui
from config.settings import KEY_JUMP, KEY_DUCK, KEY_LEFT, KEY_RIGHT
from core.gesture_engine import GestureState

pyautogui.FAILSAFE = True   # Mover mouse a esquina = stop de emergencia

KEY_MAP = {
    "JUMP":  KEY_JUMP,
    "DUCK":  KEY_DUCK,
    "LEFT":  KEY_LEFT,
    "RIGHT": KEY_RIGHT,
}

class GameController:
    def __init__(self):
        self._last_key = None

    def execute(self, gesture: GestureState):
        if gesture.action == "NONE":
            return
        key = KEY_MAP.get(gesture.action)
        if key:
            pyautogui.press(key)
            self._last_key = key