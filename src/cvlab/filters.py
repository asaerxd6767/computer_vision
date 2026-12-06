"""Convolution and simple kernels.

The implementation is intentionally a direct sliding window: slow, explicit,
and easy to check against OpenCV. Vectorised versions come later.
"""

from __future__ import annotations

import numpy as np


def _sliding_window(
    image: np.ndarray,
    kernel: np.ndarray,
    padding: str = "same",
    mode: str = "edge",
) -> np.ndarray:
    """Slide a 2-D kernel over a 2-D or 3-D image.

    This is cross-correlation: the kernel is not flipped here.
    """
    img = np.asarray(image, dtype=np.float32)
    k = np.asarray(kernel, dtype=np.float32)

    if k.ndim != 2:
        raise ValueError("kernel must be 2-D")
    if k.shape[0] % 2 == 0 or k.shape[1] % 2 == 0:
        raise ValueError("kernel dimensions must be odd")
    if img.ndim not in (2, 3):
        raise ValueError("image must be 2-D or 3-D")

    kh, kw = k.shape

    if padding == "same":
        pad_y, pad_x = kh // 2, kw // 2
        pad = ((pad_y, pad_y), (pad_x, pad_x))
        if img.ndim == 3:
            pad = (*pad, (0, 0))
        work = np.pad(img, pad, mode=mode)
        out_h, out_w = img.shape[:2]
    elif padding == "valid":
        work = img
        out_h, out_w = img.shape[0] - kh + 1, img.shape[1] - kw + 1
        if out_h <= 0 or out_w <= 0:
            raise ValueError("kernel is larger than the image")
    else:
        raise ValueError("padding must be 'same' or 'valid'")

    output = np.zeros((out_h, out_w, *img.shape[2:]), dtype=np.float32)
    for y in range(out_h):
        for x in range(out_w):
            region = work[y : y + kh, x : x + kw]
            if img.ndim == 2:
                output[y, x] = np.sum(region * k)
            else:
                output[y, x] = np.sum(region * k[..., None], axis=(0, 1))
    return output


def correlate2d(
    image: np.ndarray,
    kernel: np.ndarray,
    padding: str = "same",
    mode: str = "edge",
) -> np.ndarray:
    """Cross-correlation: the operation OpenCV calls ``filter2D``."""
    return _sliding_window(image, kernel, padding=padding, mode=mode)


def convolve2d(
    image: np.ndarray,
    kernel: np.ndarray,
    padding: str = "same",
    mode: str = "edge",
) -> np.ndarray:
    """True convolution: flip the kernel, then cross-correlate."""
    return _sliding_window(image, np.flip(np.asarray(kernel)), padding=padding, mode=mode)


def box_kernel(size: int = 3) -> np.ndarray:
    """A normalised ``size x size`` mean filter."""
    if size % 2 == 0 or size < 1:
        raise ValueError("size must be a positive odd integer")
    return np.full((size, size), 1.0 / (size * size), dtype=np.float32)


def gaussian_kernel(size: int = 5, sigma: float | None = None) -> np.ndarray:
    """A normalised 2-D Gaussian kernel."""
    if size % 2 == 0 or size < 1:
        raise ValueError("size must be a positive odd integer")
    if sigma is None:
        sigma = size / 6.0
    if sigma <= 0:
        raise ValueError("sigma must be positive")

    axis = np.arange(size, dtype=np.float32) - (size - 1) / 2.0
    xx, yy = np.meshgrid(axis, axis)
    kernel = np.exp(-(xx**2 + yy**2) / (2.0 * sigma**2))
    return (kernel / kernel.sum()).astype(np.float32)
