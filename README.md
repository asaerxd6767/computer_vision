# Computer Vision Lab

> Learning computer vision from first principles — classical image processing → features → deep learning — with Python, NumPy, and OpenCV.

[![Python 3.12](https://img.shields.io/badge/python-3.12-blue.svg)](https://www.python.org/downloads/release/python-3120/)
[![OpenCV 5](https://img.shields.io/badge/OpenCV-5.x-green.svg)](https://opencv.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

This is my public learning lab. Every lesson has a short write-up, a notebook
for exploration, a clean runnable script, and a test. The private learning
journal lives in my Obsidian vault; this repository is the code.

![Lesson 01 — image as a matrix](assets/lesson_01_overview.png)

## Progress

| Phase | Topic | Code | Status |
|---|---|---|---|
| **0** | Setup and image as a matrix | `lessons/00_setup`, `lessons/01_image_as_matrix` | ✅ |
| **1** | Fundamentals: colour, point operations, histograms | `lessons/02`–`04` | 🚧 |
| **2** | Filtering and edges | `lessons/05`–`06` | ⬜ |
| **3** | Geometry, segmentation, features | `lessons/07`–`09` | ⬜ |
| **4** | Motion and video | `lessons/10` | ⬜ |
| **5** | Classical ML for vision | `lessons/11` | ⬜ |
| **6** | Deep learning for vision | `lessons/12` | ⬜ |

## Repository map

```text
computer_vision/
├── src/cvlab/                 # reusable helpers, built lesson by lesson
│   ├── io.py                  # load/save, BGR↔RGB, dtype/range
│   ├── color.py               # grayscale methods
│   ├── filters.py             # convolution, box/Gaussian kernels
│   ├── edges.py               # Sobel and normalisation
│   ├── metrics.py             # MSE, PSNR, SSIM
│   └── viz.py                 # matplotlib grids
├── lessons/
│   ├── 00_setup/
│   └── 01_image_as_matrix/    # README.md + lesson.ipynb + main.py
├── projects/                  # capstones
├── data/
│   ├── samples/               # tiny committed images
│   └── raw/                   # downloaded datasets (gitignored)
├── outputs/                   # generated figures (gitignored)
├── assets/                    # images used in the READMEs
├── tests/
├── scripts/
├── AGENTS.md
└── pyproject.toml
```

## Setup

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/asaerxd6767/computer_vision.git
cd computer_vision
uv sync
uv run python lessons/00_setup/check_env.py
```

## Run a lesson

```bash
uv run python lessons/01_image_as_matrix/main.py
uv run jupyter lab --no-browser
```

The notebook is for exploration; `main.py` is the clean, repeatable version.

## Learning path

| Phase | Weeks | Focus | Source bridge |
|---|---|---|---|
| 0 | 0–1 | environment, NumPy images, I/O | MATLAB → Python |
| 1 | 1–3 | colour spaces, grayscale, point ops, histograms | Image Processing Lec 01–08 |
| 2 | 3–5 | convolution, smoothing, sharpening, Sobel/Canny | course gap + Szeliski ch. 3 |
| 3 | 5–8 | interpolation, warping, morphology, contours, features | course gap + Szeliski ch. 4–7 |
| 4 | 8–9 | frame differencing, background subtraction, optical flow | Image Processing Lec 09 |
| 5 | 9–11 | PCA/eigenfaces, kNN/SVM on features, evaluation | ML / Data Mining |
| 6 | 11–14 | CNNs, augmentation, transfer learning, detection | Deep Learning course |

## Projects

| Project | Skills | Status |
|---|---|---|
| Document scanner | edges → contours → perspective transform → threshold | planned |
| Motion counter | background subtraction, tracking | planned |
| Face recognition | classical features → embeddings | planned |

## Setup notes

- OpenCV is installed **headless** because the lab runs in WSL without a
  display. Use `cvlab.viz` / matplotlib, not `cv2.imshow`.
- Webcam lessons use a sample video file. Real-time windows are easier on
  Windows Python.
- Sample images are committed in `data/samples/` so every lesson is
  reproducible. Large datasets go in `data/raw/`, which is gitignored.

## Credits

- Richard Szeliski, *Computer Vision: Algorithms and Applications*, 2nd ed.
  (free PDF at [szeliski.org/Book](https://szeliski.org/Book/)).
- *Computer Vision: Foundations and Applications*, Stanford course reader by
  Ranjay Krishna.
- Sample images from [scikit-image](https://scikit-image.org/) (NASA astronaut,
  public domain; coins).

## License

MIT — see [LICENSE](LICENSE).
