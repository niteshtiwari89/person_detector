# Real-Time People & Crowd Counting System

This project provides two counting approaches:

1. **People Counting** using YOLOv8 + ByteTrack
2. **Crowd Counting** using CSRNet

---

## Features

### People Counting

* Person Detection using YOLOv8
* Person Tracking using ByteTrack
* Unique Person ID Tracking
* Virtual Line Crossing Detection
* IN Count Tracking
* Video File and Camera Support

### Crowd Counting

* CSRNet-based Crowd Estimation
* Crowd Count from Images
* Crowd Count from CCTV/Video Streams
* Dense Crowd Handling (Festivals, Rallies, Processions, Religious Gatherings)

---

## Project Structure

```text
python/
├── app
│   ├── counting
│   │   └── counter.py
│   │
│   ├── crowd
│   │   ├── weights
│   │   │   └── csrnet.pth
│   │   ├── csrnet.py
│   │   ├── predictor.py
│   │   ├── image_count.py
│   │   └── cctv_count.py
│   │
│   ├── detection
│   │   └── detector.py
│   │
│   ├── tracking
│   │   └── tracker.py
│   │
│   ├── utils
│   │   └── draw.py
│   │
│   ├── example
│   │   ├── 3.mp4
│   │   └── crowd.jpg
│   │
│   ├── models
│   │   └── yolov8m.pt
│   │
│   ├── config.py
│   └── main.py
│
├── output
│   └── logs
│
├── requirements.txt
└── README.md
```

---

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run People Counting

Uses YOLOv8 + ByteTrack to count unique people crossing a predefined line.

```bash
python -m app.main
```

Output:

* Bounding Boxes
* Tracking IDs
* Centroid Points
* IN Count

---

## Run Crowd Counting on Image

Place image inside:

```text
app/example/
```

Run:

```bash
python -m app.crowd.image_count
```

Output:

```text
Estimated Crowd Count: XXXX
```

---

## Run Crowd Counting on CCTV / Video

Update video source inside:

```text
app/crowd/cctv_count.py
```

Run:

```bash
python -m app.crowd.cctv_count
```

Output:

```text
Current Crowd: XXXX
```

---

## Important Note

### People Counting

Provides:

```text
Unique Person Count
```

using:

```text
YOLOv8 + ByteTrack
```

Suitable for:

* Entrances
* Offices
* Shops
* Walkways
* Gates

---

### Crowd Counting

Provides:

```text
Current Crowd Size
```

using:

```text
CSRNet
```

Suitable for:

* Festivals
* Political Rallies
* Religious Gatherings
* Public Events
* Processions
* Dense Crowds

---

## Hardware Used

Tested on:

```text
RAM      : 8 GB
GPU      : NVIDIA GTX 1650
Python   : 3.10
```

---

## Future Improvements

* Multi-Camera Support
* Crowd Density Heatmaps
* Alert System
* Dashboard Integration
* Entry/Exit Analytics
* Real-Time CCTV Monitoring
* Database Logging
