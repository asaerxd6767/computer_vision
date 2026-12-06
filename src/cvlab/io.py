"""Image input/output helpers.

Conventions used throughout the lab:

* colour images are RGB with shape ``(H, W, 3)`` and dtype ``uint8``;
* grayscale images are ``(H, W)`` with dtype ``uint8``;
* OpenCV reads images as BGR, so every loader here converts to RGB.
"""

from __future__ import annotations

from pathlib import Path

import cv2
import numpy as np

PathLike = str | Path


def load_image(path: PathLike, *, color: bool = True) -> np.ndarray:
    """Load an image as RGB ``(H, W, 3)`` or grayscale ``(H, W)``, uint8.

    Parameters
    ----------
    path:
        File to read.
    color:
        When ``True`` return RGB; when ``False`` return a single-channel image.
    """
    file = Path(path)
    if not file.exists():
        raise FileNotFoundError(f"Image not found: {file}")

    flag = cv2.IMREAD_COLOR if color else cv2.IMREAD_GRAYSCALE
    image = cv2.imread(str(file), flag)
    if image is None:
        raise ValueError(f"OpenCV could not decode: {file}")

    return cv2.cvtColor(image, cv2.COLOR_BGR2RGB) if color else image


def save_image(path: PathLike, image: np.ndarray) -> Path:
    """Write an RGB or grayscale image to disk and return the path."""
    file = Path(path)
    file.parent.mkdir(parents=True, exist_ok=True)

    output = image
    if image.ndim == 3 and image.shape[2] == 3:
        output = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

    if not cv2.imwrite(str(file), output):
        raise ValueError(f"Could not write image: {file}")
    return file


def to_rgb(image: np.ndarray) -> np.ndarray:
    """Convert a BGR uint8 image to RGB. Grayscale images pass through."""
    if image.ndim == 3 and image.shape[2] == 3:
        return cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    return image


def to_uint8(image: np.ndarray) -> np.ndarray:
    """Clip to ``[0, 255]`` and cast to uint8.

    Float images whose maximum is at most ``1.0`` are assumed to be in
    ``[0, 1]`` and are scaled by 255 first.
    """
    array = np.asarray(image)
    if array.dtype == np.uint8:
        return array.copy()

    if np.issubdtype(array.dtype, np.floating):
        maximum = float(array.max()) if array.size else 0.0
        if maximum <= 1.0:
            array = array * 255.0

    return np.clip(array, 0, 255).astype(np.uint8)


def to_float01(image: np.ndarray) -> np.ndarray:
    """Convert an image to float32 in ``[0, 1]``.

    uint8 input is divided by 255. Float input already in ``[0, 1]`` is only
    clipped; float input above 1 is assumed to be on the 0--255 scale.
    """
    array = np.asarray(image)
    if array.dtype == np.uint8:
        return array.astype(np.float32) / 255.0

    array = array.astype(np.float32)
    if array.size and float(array.max()) > 1.0:
        array = array / 255.0
    return np.clip(array, 0.0, 1.0)
