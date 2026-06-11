import cv2
from PIL import Image

from app.crowd.predictor import CrowdPredictor

# Test with video first
VIDEO_SOURCE = "app/example/3.mp4"

predictor = CrowdPredictor()

cap = cv2.VideoCapture(VIDEO_SOURCE)

frame_count = 0
latest_count = 0

while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame_count += 1

    # Run CSRNet every 30 frames
    if frame_count % 30 == 0:

        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        pil_image = Image.fromarray(rgb)

        latest_count = predictor.predict(
            pil_image
        )

        print(
            f"Current Crowd: {latest_count}"
        )

    cv2.putText(
        frame,
        f"Crowd: {latest_count}",
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow(
        "Crowd Counter",
        frame
    )

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()