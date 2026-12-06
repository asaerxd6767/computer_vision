"""cvlab -- a small computer-vision toolkit built while learning.

The package grows lesson by lesson. Functions are deliberately small and
readable: the goal is understanding, not production hardening.
"""

from cvlab.color import to_grayscale
from cvlab.io import load_image, save_image, to_float01, to_rgb, to_uint8
from cvlab.viz import save_grid, show_grid, show_image

__all__ = [
    "load_image",
    "save_image",
    "to_rgb",
    "to_uint8",
    "to_float01",
    "to_grayscale",
    "show_image",
    "show_grid",
    "save_grid",
]

__version__ = "0.1.0"
