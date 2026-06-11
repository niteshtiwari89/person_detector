import os
from PIL import Image

from app.crowd.predictor import CrowdPredictor

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

IMAGE_PATH = os.path.join(
    BASE_DIR,
    "example",
    "crowd.jpg"   
)


if not os.path.exists(IMAGE_PATH):
    print("Image file not found")
    exit()

try:
    image = Image.open(IMAGE_PATH).convert("RGB")
except Exception as e:
    print(f"Failed to open image: {e}")
    exit()

print("Image Loaded Successfully")

predictor = CrowdPredictor()

count = predictor.predict(image)

print(f"\nEstimated Crowd Count: {count}")