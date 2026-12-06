# 01 — Foundations

> **Big question:** how is an image represented, and what can I do to it one
> pixel at a time?

This phase builds the vocabulary every later algorithm assumes.

## Notebooks in order

| # | Notebook | Idea |
|---|---|---|
| 01 | `01_images_as_matrices.ipynb` | shape, dtype, range, indexing, channels, grayscale, overflow |
| 02 | `02_color_spaces.ipynb` | RGB vs HSV vs Lab; when each space earns its keep |
| 03 | `03_point_operations.ipynb` | brightness, contrast, negative, thresholding |
| 04 | `04_histograms.ipynb` | histogram, equalisation, why contrast is a distribution |

## Checkpoint

Without notes, I can:

- [ ] state shape, dtype, and range for a loaded image;
- [ ] crop and annotate an image without confusing `x` and `y`;
- [ ] explain BGR vs RGB with real pixel values;
- [ ] implement average, lightness, and weighted grayscale;
- [ ] explain `uint8` overflow and fix it with `int16` + `clip`;
- [ ] explain what a histogram shows that a mean cannot.

## Sources

- Image Processing Lec 01–08 (image model, colour, point operations, histograms)
- Stanford reader §1–2
- Szeliski, *Computer Vision: Algorithms and Applications*, §2.3 and §3.1

## Note

The notebooks are the lessons. `cvlab/` holds only helpers that are reused
across notebooks; the explanation and the first implementation stay here.
