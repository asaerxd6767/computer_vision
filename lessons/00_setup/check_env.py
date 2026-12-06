"""Check that the computer-vision environment is ready."""

from __future__ import annotations

import sys

import cv2
import matplotlib
import numpy as np
import skimage
import sklearn


def main() -> None:
    print(f"Python       {sys.version.split()[0]}")
    print(f"NumPy        {np.__version__}")
    print(f"OpenCV       {cv2.__version__}")
    print(f"matplotlib   {matplotlib.__version__}")
    print(f"scikit-image {skimage.__version__}")
    print(f"scikit-learn {sklearn.__version__}")
    print("Environment OK")


if __name__ == "__main__":
    main()
