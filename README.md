# Computer Vision — Learning Journey

> A notebook-first path from pixels to deep learning. One concept per notebook:
> the theory, the code, the figure, the traps, and the exercises.

This is a **personal learning repository**, not a portfolio. There are no
badges, no CI pipeline, and no polished `main.py` hiding the learning. The
notebooks are the record. If a cell cannot be explained, the lesson is not
finished.

## Start here

```bash
uv sync
uv run jupyter lab
```

Then open `00_orientation/00_environment.ipynb` and run it cell by cell.

## The journey

| Stage | Folder | Notebooks | The question it answers |
|---|---|---|---|
| 0 | `00_orientation` | 00 environment | Can I run the stack? |
| 1 | `01_foundations` | 01 images · 02 colour · 03 point ops · 04 histograms | How is an image represented and changed pixel by pixel? |
| 2 | `02_filtering` | 05 convolution · 06 edges | How do neighbours reveal structure? |
| 3 | `03_geometry` | 07 transforms | How do I move pixels without lying? |
| 4 | `04_segmentation` | 08 segmentation & morphology | How do pixels become regions? |
| 5 | `05_features` | 09 features & matching | What makes a point recognisable? |
| 6 | `06_motion` | 10 video | How do I use time? |
| 7 | `07_ml_vision` | 11 classical ML | How do I classify features honestly? |
| 8 | `08_deep_learning` | 12 CNNs | What changes when features are learned? |

Later notebooks are the path ahead; each phase has a `README.md` with its
checkpoint and sources.

## How a lesson works

Every notebook follows the same shape:

1. **Why this matters** and the source (course lecture, book section).
2. **The idea in plain language**, then the maths in LaTeX.
3. **Runnable code**, usually implemented by hand before calling OpenCV.
4. **A figure** that makes the idea visible.
5. **Traps** — the mistakes that cost hours.
6. **Exercises** with collapsible solution sketches.
7. **Before you move on** — a checklist phrased as “I can …”.

`cvlab/` holds only helpers that several notebooks reuse. The first
implementation always lives in the notebook, where it can be read and broken.

## Study loop

1. Read the notebook without running it.
2. Predict each cell's output.
3. Run cell by cell; stop at every surprise.
4. Break it: change a parameter, delete a line, explain the result.
5. Close the notebook and re-implement the key function from memory.
6. Write the session note in Obsidian: what you can explain, the evidence,
   what is still fuzzy.

## Repository map

```text
computer_vision/
├── 00_orientation/          # environment + how to study
├── 01_foundations/          # images, colour, point operations, histograms
├── 02_filtering/            # convolution, edges
├── 03_geometry/             # interpolation, affine, homography
├── 04_segmentation/         # thresholding, morphology, contours
├── 05_features/             # Harris, ORB/SIFT, matching, HOG
├── 06_motion/               # frame differencing, background, optical flow
├── 07_ml_vision/            # HOG + classifiers, PCA/eigenfaces
├── 08_deep_learning/        # CNNs, augmentation, transfer learning
├── projects/                # capstones, after the relevant phase
├── cvlab/                   # small reusable helpers
├── data/
│   ├── samples/             # tiny committed images
│   └── raw/                 # datasets and videos (gitignored)
├── pyproject.toml
├── AGENTS.md                # mentor/repo contract
└── README.md
```

## Environment

- Python 3.12, dependencies managed with [uv](https://docs.astral.sh/uv/).
- OpenCV is installed **headless** because the lab runs in WSL without a
  display. Use Matplotlib (`cvlab.viz`) instead of `cv2.imshow`.
- Notebooks find the repository root by walking up to `pyproject.toml`, so
  Jupyter can be started from the root or from a phase folder.
- Webcam/video lessons work better on Windows Python; in WSL, use a clip in
  `data/raw/`.

## Sources

- Image Processing course, Lec 01–09 (the MATLAB foundation).
- Machine Learning course, Lec 01–07.
- *Computer Vision: Foundations and Applications*, Stanford reader by Ranjay
  Krishna.
- Szeliski, *Computer Vision: Algorithms and Applications*, 2nd ed. — free PDF
  at [szeliski.org/Book](https://szeliski.org/Book/).
- *Learning OpenCV 5 Computer Vision with Python* — the OpenCV lab manual.
- Solem, *Programming Computer Vision with Python* — from-scratch algorithms.

Sample images come from [scikit-image](https://scikit-image.org/) (NASA
astronaut, public domain; coins).

## License

MIT — see [LICENSE](LICENSE).
