from ultralytics import YOLO
from app.config import MODEL_PATH, CONFIDENCE


class PersonDetector:

    def __init__(self):
        self.model = YOLO(MODEL_PATH)

    def detect(self, frame):

        results = self.model(
            frame,
            conf=CONFIDENCE,
            verbose=False
        )[0]

        return results