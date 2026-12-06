"""Create the small sample images used by the lessons."""

from __future__ import annotations

from pathlib import Path

from skimage import data
from skimage.io import imsave

ROOT = Path(__file__).resolve().parents[1]
SAMPLES = ROOT / "data" / "samples"


def main() -> None:
    SAMPLES.mkdir(parents=True, exist_ok=True)
    imsave(SAMPLES / "astronaut.png", data.astronaut(), check_contrast=False)
    imsave(SAMPLES / "coins.png", data.coins(), check_contrast=False)
    print(f"Wrote sample images to {SAMPLES}")


if __name__ == "__main__":
    main()
