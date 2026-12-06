# Lesson 01 — Image as a Matrix

**Goal:** stop thinking of an image as a picture and start seeing it as a
NumPy array with a shape, a dtype, and a value range.

## Run

```bash
uv run python lessons/01_image_as_matrix/main.py
```

The script prints the array properties, compares OpenCV's BGR pixel with the
RGB pixel, builds the three grayscale versions, and saves an overview figure to
`outputs/lesson_01/overview.png`.

## What to notice

| Idea | What it means here |
|---|---|
| `shape` | `(512, 512, 3)` = height, width, channels |
| `dtype` | `uint8` — values are integers in `0..255` |
| `range` | `0` is black, `255` is white |
| BGR vs RGB | OpenCV loads BGR; Matplotlib draws RGB |
| Channels | `rgb[..., 0]` is a full 2-D image, not a colour |
| Grayscale | three different formulas, three different results |

## The three grayscale methods

| Method | Formula | Note |
|---|---|---|
| Average | `(R + G + B) / 3` | simplest, often too dark |
| Lightness | `(max(R,G,B) + min(R,G,B)) / 2` | the course's midterm method |
| Weighted | `0.299R + 0.587G + 0.114B` | BT.601 luma; what OpenCV uses |

## Exercises

1. Print pixel `(0, 0)` before and after swapping R and B.
2. Crop the top-left `100 x 100` region and display it.
3. Compute the mean absolute difference between the average and weighted grayscale images.
4. Explain why `np.uint8(200) + np.uint8(100)` does not equal `300`.

## Next

Lesson 02 — colour spaces and grayscale methods in depth.
