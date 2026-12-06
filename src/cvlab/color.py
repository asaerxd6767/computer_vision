"""Colour conversions, including the three grayscale methods from the course."""

from __future__ import annotations

import numpy as np

from cvlab.io import to_float01

Weighted = "weighted"
Average = "average"
Lightness = "lightness"
METHODS = (Average, Lightness, Weighted)


def to_grayscale(image: np.ndarray, method: str = Weighted) -> np.ndarray:
    """Convert an RGB image to grayscale uint8 ``(H, W)``.

    Methods
    -------
    ``average``
        ``(R + G + B) / 3`` -- simplest, tends to look too dark.
    ``lightness``
        ``(max(R, G, B) + min(R, G, B)) / 2`` -- the course's midterm method.
    ``weighted``
        ``0.299 R + 0.587 G + 0.114 B`` -- ITU-R BT.601 luma, what OpenCV's
        ``cvtColor(..., COLOR_RGB2GRAY)`` uses (up to rounding).
    """
    array = np.asarray(image)
    if array.ndim == 2:
        return array.astype(np.uint8, copy=True)
    if array.ndim != 3 or array.shape[2] != 3:
        raise ValueError("Expected an RGB image with shape (H, W, 3)")

    rgb = to_float01(array)
    red, green, blue = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    key = method.lower()

    if key == Average:
        gray = (red + green + blue) / 3.0
    elif key == Lightness:
        gray = (np.max(rgb, axis=2) + np.min(rgb, axis=2)) / 2.0
    elif key == Weighted:
        gray = 0.299 * red + 0.587 * green + 0.114 * blue
    else:
        raise ValueError(f"Unknown method {method!r}; choose one of {METHODS}")

    return np.clip(gray * 255.0, 0, 255).astype(np.uint8)
