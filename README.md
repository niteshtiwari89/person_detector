# Real-Time People Counter

This project detects, tracks, and counts people crossing a virtual line using YOLOv8 and ByteTrack.

## Project Structure

```text
python/
├── app/
│   ├── counting/
│   ├── detection/
│   ├── example/
│   │   └── 3.mp4
│   ├── models/
│   │   └── yolov8m.pt
│   ├── tracking/
│   ├── utils/
│   ├── config.py
│   └── main.py
├── output/
├── requirements.txt
└── README.md
```

## Installation

Install all required packages:

```bash
pip install -r requirements.txt
```

Or manually:

```bash
pip install ultralytics supervision opencv-python numpy
```

## Configuration

Open `app/config.py` and configure:

```python
MODEL_PATH = "app/models/yolov8m.pt"

CAMERA_SOURCE = "app/example/3.mp4"   # Video file
# CAMERA_SOURCE = 0                   # Webcam

CONFIDENCE = 0.4
LINE_Y = 220
MIN_AREA = 1000
```

## Run Application

From the project root directory:

```bash
python -m app.main
```

## Features

* Person Detection using YOLOv8
* Person Tracking using ByteTrack
* Unique Tracking IDs
* Centroid Visualization
* Virtual Line Crossing Detection
* IN Person Counting
* Video File and Webcam Support

## Output

The application displays:

* Green Bounding Boxes
* Person IDs
* Red Centroid Dots
* Counting Line
* Total IN Count

Press **ESC** to close the application.
