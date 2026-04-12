import pyautogui
import time

def test_keyboard_emulation():
    print("=== TEST DE EMULACION DE TECLADO ===")
    print("Este script validara que PyAutoGUI puede presionar teclas.")
    print("Instrucciones:")
    print("1. Abre un Bloc de Notas o pon el cursor en una terminal donde se pueda escribir.")
    print("2. Tienes 5 segundos para prepararte...")
    print("------------------------------------------------")
    
    for i in range(5, 0, -1):
        print(f"{i}...")
        time.sleep(1)
        
    print("[INFO] Enviando pulsaciones: UP, DOWN, LEFT, RIGHT...")
    
    try:
        pyautogui.press("up")
        time.sleep(0.5)
        pyautogui.press("down")
        time.sleep(0.5)
        pyautogui.press("left")
        time.sleep(0.5)
        pyautogui.press("right")
        time.sleep(0.5)
        
        print("\n[EXITO] Se enviaron las teclas. ¿Viste movimiento o texto en tu pantalla?")
    except Exception as e:
        print(f"\n[ERROR] Fallo la emulacion: {e}")

if __name__ == "__main__":
    test_keyboard_emulation()
