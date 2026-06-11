import cv2
import supervision as sv

from app.config import (
    CAMERA_SOURCE,
    MIN_AREA
)

from app.detection.detector import (
    PersonDetector
)

from app.tracking.tracker import (
    PersonTracker
)

from app.counting.counter import (
    PersonCounter
)

from app.utils.draw import draw


detector = PersonDetector()

tracker = PersonTracker()

counter = PersonCounter()

cap = cv2.VideoCapture(
    CAMERA_SOURCE
)

while True:

    success, frame = cap.read()

    if not success:
        break

    # YOLO
    results = detector.detect(
        frame
    )

    detections = (
        sv.Detections
        .from_ultralytics(results)
    )

    # PERSON CLASS ONLY
    detections = detections[
        detections.class_id == 0
    ]

    # FILTERS
    if len(detections) > 0:

        detections = detections[
            detections.confidence > 0.5
        ]

        areas = (
            (detections.xyxy[:, 2] -
             detections.xyxy[:, 0])
            *
            (detections.xyxy[:, 3] -
             detections.xyxy[:, 1])
        )

        detections = detections[
            areas > MIN_AREA
        ]

    # TRACK
    tracked = tracker.update(
        detections
    )

    # COUNT
    total_in = counter.update(
        tracked
    )

    # DRAW
    frame = draw(
        frame,
        tracked,
        total_in
    )

    cv2.imshow(
        "People Counter",
        frame
    )

    if cv2.waitKey(1) == 27:
        break

cap.release()

cv2.destroyAllWindows()