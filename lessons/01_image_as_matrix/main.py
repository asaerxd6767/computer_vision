"""Lesson 01 -- an image is just a matrix.

Run from the repository root:

    uv run python lessons/01_image_as_matrix/main.py
"""

from __future__ import annotations

from pathlib import Path

import cv2
import numpy as np
from skimage import data

from cvlab.color import to_grayscale
from cvlab.io import load_image, save_image
from cvlab.viz import save_grid

ROOT = Path(__file__).resolve().parents[2]
SAMPLE = ROOT / "data" / "samples" / "astronaut.png"
OUTPUT = ROOT / "outputs" / "lesson_01"


def get_rgb() -> np.ndarray:
    """Load the committed sample, or fall back to scikit-image's copy."""
    if SAMPLE.exists():
        return load_image(SAMPLE)
    print(f"{SAMPLE} not found; using skimage.data.astronaut()")
    return data.astronaut()


def main() -> None:
    rgb = get_rgb()
    height, width = rgb.shape[:2]

    print("--- image as a matrix ---")
    print(f"shape       : {rgb.shape}  (H, W, C)")
    print(f"dtype       : {rgb.dtype}")
    print(f"range       : {int(rgb.min())} .. {int(rgb.max())}")
    print(f"pixels      : {height * width:,}")
    print(f"memory      : {rgb.nbytes / 1024:.1f} KiB")

    # OpenCV reads BGR by default; our loader converts to RGB.
    if SAMPLE.exists():
        bgr = cv2.imread(str(SAMPLE))
    else:
        bgr = cv2.cvtColor(data.astronaut(), cv2.COLOR_RGB2BGR)
    print(f"\nOpenCV first pixel (BGR): {bgr[0, 0].tolist()}")
    print(f"RGB first pixel         : {rgb[0, 0].tolist()}")

    red, green, blue = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    gray_average = to_grayscale(rgb, "average")
    gray_lightness = to_grayscale(rgb, "lightness")
    gray_weighted = to_grayscale(rgb, "weighted")

    OUTPUT.mkdir(parents=True, exist_ok=True)
    save_image(OUTPUT / "gray_average.png", gray_average)
    save_image(OUTPUT / "gray_lightness.png", gray_lightness)
    save_image(OUTPUT / "gray_weighted.png", gray_weighted)

    save_grid(
        OUTPUT / "overview.png",
        [rgb, red, green, blue, gray_average, gray_lightness, gray_weighted],
        titles=[
            "RGB",
            "Red channel",
            "Green channel",
            "Blue channel",
            "Average",
            "Lightness",
            "Weighted (BT.601)",
        ],
        ncols=4,
        dpi=100,
    )

    difference = np.abs(
        gray_weighted.astype(np.int16) - gray_average.astype(np.int16)
    ).mean()
    print(f"\nweighted vs average mean |diff|: {difference:.2f}")
    print(f"figures saved to: {OUTPUT}")


if __name__ == "__main__":
    main()
