"""Edge detection building blocks."""

from __future__ import annotations

import numpy as np

from cvlab.filters import correlate2d

SOBEL_X = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], dtype=np.float32)
SOBEL_Y = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]], dtype=np.float32)


def sobel(image: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Return ``(gx, gy, magnitude, direction)`` for a grayscale image."""
    gray = np.asarray(image, dtype=np.float32)
    if gray.ndim != 2:
        raise ValueError("sobel expects a 2-D grayscale image")

    gx = correlate2d(gray, SOBEL_X)
    gy = correlate2d(gray, SOBEL_Y)
    magnitude = np.hypot(gx, gy)
    direction = np.arctan2(gy, gx)
    return gx, gy, magnitude, direction


def normalize_uint8(image: np.ndarray) -> np.ndarray:
    """Stretch the image's range to ``[0, 255]`` for display."""
    array = np.asarray(image, dtype=np.float32)
    low = float(array.min()) if array.size else 0.0
    high = float(array.max()) if array.size else 0.0
    if high - low < 1e-8:
        return np.zeros(array.shape, dtype=np.uint8)
    return ((array - low) / (high - low) * 255.0).astype(np.uint8)
