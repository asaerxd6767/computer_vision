# 04 — Segmentation & Morphology

> **Big question:** how do I turn pixels into regions?

Thresholding gives a mask; morphology cleans it; contours describe it. This is
the bridge from filtering to object-level reasoning.

## Notebook

| # | Notebook | Idea |
|---|---|---|
| 08 | `08_segmentation_morphology.ipynb` | global/adaptive thresholding, erosion, dilation, opening, closing, contours |

## Checkpoint

- [ ] I can explain why a global threshold fails under uneven lighting.
- [ ] I can use adaptive thresholding and say what the block size does.
- [ ] I can predict the effect of erosion vs dilation on a binary mask.
- [ ] I can find contours and filter them by area and shape.
- [ ] I can explain the difference between a contour and a mask.

## Sources

- Image Processing Lec 07–09 — thresholding and segmentation
- Szeliski §3.5–3.6
- *Learning OpenCV 5* — morphology and contours
