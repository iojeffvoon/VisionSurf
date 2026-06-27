import cv2
import time
from config.settings import FLIP_CAMERA, CAMERA_INDEX

def verify_flip():
    print(f"=== VERIFICACIÓN DE ESPEJO (FLIP) ===")
    print(f"Modo FLIP_CAMERA: {FLIP_CAMERA}")
    
    cap = cv2.VideoCapture(CAMERA_INDEX)
    if not cap.isOpened():
        print("[ERROR] No se pudo abrir la cámara.")
        return

    print("[INFO] Abriendo cámara... busca la ventana emergente.")
    print("[INFO] Presiona cualquier tecla en la ventana de la cámara para cerrar.")
    
    ret, frame = cap.read()
    if ret:
        if FLIP_CAMERA:
            frame = cv2.flip(frame, 1)
        
        # Añadir texto de guía
        cv2.putText(frame, "Levanta tu mano IZQUIERDA real", (50, 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(frame, "Debe aparecer en el lado IZQUIERDO del video", (50, 90), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 1)
        
        cv2.imshow("Verificacion Mirror-Fix", frame)
        cv2.waitKey(0)
    
    cap.release()
    cv2.destroyAllWindows()
    print("=== FIN DE VERIFICACIÓN ===")

if __name__ == "__main__":
    verify_flip()
