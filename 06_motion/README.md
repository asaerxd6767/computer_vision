# 06 — Motion & Video

> **Big question:** how do I use time as an extra dimension?

A video is a sequence of images plus the assumption that consecutive frames are
related. That assumption is enough to detect motion, subtract backgrounds, and
estimate optical flow.

## Notebook

| # | Notebook | Idea |
|---|---|---|
| 10 | `10_motion_video.ipynb` | frame differencing, background subtraction, optical flow, simple tracking |

## Checkpoint

- [ ] I can read frames with `cv2.VideoCapture` and know its limits.
- [ ] I can detect motion by differencing consecutive frames.
- [ ] I can explain why a running average is a background model.
- [ ] I can compute dense optical flow and interpret the colour coding.
- [ ] I can track a simple object across frames without losing it immediately.

## Sources

- Image Processing Lec 09 — motion
- Szeliski §8
- *Learning OpenCV 5* — video and optical flow

> This phase needs a video file. Webcam capture is easier on Windows Python;
> in WSL, use a sample clip in `data/raw/`.
