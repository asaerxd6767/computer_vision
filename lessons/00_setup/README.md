# Lesson 00 — Setup check

**Goal:** prove that the environment can import the whole stack and that
OpenCV, NumPy, Matplotlib, scikit-image, and scikit-learn agree on their
versions.

## Run

```bash
uv run python lessons/00_setup/check_env.py
```

Expected output looks like:

```text
Python       3.12.3
NumPy        2.5.5
OpenCV       5.1.0
matplotlib   3.11.2
scikit-image 0.26.0
scikit-learn 1.9.1
Environment OK
```

## Note: headless OpenCV

This repo uses `opencv-python-headless` because the lab runs in WSL without a
display. Do not call `cv2.imshow`; use the helpers in `cvlab.viz` instead.

For webcam or real-time windows, run the script on Windows Python or use a
sample video file with `cv2.VideoCapture`.
