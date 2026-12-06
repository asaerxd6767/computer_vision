# 02 — Filtering & Edges

> **Big question:** how do I change a pixel using its neighbours, and how does
> that reveal structure?

Filtering is the first genuinely local operation. It is also where the course
left a gap, so we implement convolution by hand before trusting OpenCV.

## Notebooks in order

| # | Notebook | Idea |
|---|---|---|
| 05 | `05_convolution.ipynb` | correlation vs convolution, box and Gaussian kernels, padding |
| 06 | `06_edge_detection.ipynb` | Sobel, Laplacian, gradient magnitude, Canny |

## Checkpoint

- [ ] I can implement a 2-D convolution with a sliding window.
- [ ] I can explain why convolution flips the kernel and correlation does not.
- [ ] I can normalise a smoothing kernel and explain what happens if I do not.
- [ ] I can compute gradient magnitude and direction for a simple edge.
- [ ] I can explain each Canny stage: blur, gradient, non-max suppression, hysteresis.

## Sources

- Szeliski §3.2–3.3
- Stanford reader — filtering and edges
- *Learning OpenCV 5* — `filter2D`, `Sobel`, `Canny`
