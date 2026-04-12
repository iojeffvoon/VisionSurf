"""
Wrapper de OpenCV con optimizaciones anti-lag.
Responsabilidad única: proveer frames limpios y recientes.
"""
import cv2, time
from config.settings import *
from utils.helpers import resize_frame

class Camera:
    def __init__(self):
        self._cap = cv2.VideoCapture(CAMERA_INDEX)
        self._cap.set(cv2.CAP_PROP_FRAME_WIDTH,  CAPTURE_WIDTH)
        self._cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAPTURE_HEIGHT)
        self._cap.set(cv2.CAP_PROP_FPS,          TARGET_FPS)
        self._cap.set(cv2.CAP_PROP_BUFFERSIZE,   BUFFER_SIZE)  # ← Anti-lag clave
        self._frame_id = 0

    def read(self) -> RawFrame | None:
        ret, frame = self._cap.read()
        if not ret:
            return None
        self._frame_id += 1
        return RawFrame(
            image     = frame,
            image_rgb = cv2.cvtColor(resize_frame(frame, 640, 480), cv2.COLOR_BGR2RGB),
            timestamp = time.time(),
            frame_id  = self._frame_id
        )

    def release(self):
        self._cap.release()