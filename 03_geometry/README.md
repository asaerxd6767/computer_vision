# 03 — Geometry

> **Big question:** how do I move pixels to new positions without lying about
> the image?

Resizing, rotating, and perspective warping are all resampling problems. The
maths is small; the traps are interpolation and coordinate conventions.

## Notebook

| # | Notebook | Idea |
|---|---|---|
| 07 | `07_geometric_transforms.ipynb` | interpolation, affine transforms, homography, perspective warp |

## Checkpoint

- [ ] I can explain nearest, bilinear, and bicubic interpolation.
- [ ] I can build a rotation matrix and apply it with `warpAffine`.
- [ ] I can map four source points to four destination points with a homography.
- [ ] I can order the four corners of a document (TL, TR, BR, BL).
- [ ] I can explain why warping cannot recover detail that was never sampled.

## Sources

- Image Processing Lec 06–08 — geometric transforms
- Szeliski §3.4
- Stanford reader — image warping

## Why this phase matters

The document-scanner capstone is almost entirely this notebook plus edges and
thresholding.
