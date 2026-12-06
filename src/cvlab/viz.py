"""Matplotlib helpers for showing and saving images.

The lab is headless (WSL), so ``cv2.imshow`` is deliberately not used.
"""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

PathLike = str | Path


def _cmap_for(image: np.ndarray, cmap: str | None) -> str | None:
    """Use a gray colormap by default for 2-D images."""
    if cmap is None and image.ndim == 2:
        return "gray"
    return cmap


def show_image(
    image: np.ndarray,
    title: str | None = None,
    cmap: str | None = None,
    figsize: tuple[float, float] = (5, 5),
):
    """Show one image and return the matplotlib figure."""
    fig, ax = plt.subplots(figsize=figsize)
    ax.imshow(image, cmap=_cmap_for(image, cmap))
    ax.axis("off")
    if title:
        ax.set_title(title)
    fig.tight_layout()
    return fig


def show_grid(
    images: Sequence[np.ndarray],
    titles: Sequence[str] | None = None,
    cmap: str | None = None,
    ncols: int = 3,
    figsize: tuple[float, float] | None = None,
):
    """Show images in a grid and return the matplotlib figure."""
    count = len(images)
    if count == 0:
        raise ValueError("show_grid needs at least one image")

    ncols = max(1, min(ncols, count))
    nrows = (count + ncols - 1) // ncols
    if figsize is None:
        figsize = (4 * ncols, 4 * nrows)

    fig, axes = plt.subplots(nrows, ncols, figsize=figsize, squeeze=False)
    for ax in axes.ravel():
        ax.axis("off")

    labels = list(titles) if titles is not None else [None] * count
    for ax, image, label in zip(axes.ravel(), images, labels, strict=False):
        ax.imshow(image, cmap=_cmap_for(image, cmap))
        if label:
            ax.set_title(label)

    fig.tight_layout()
    return fig


def save_grid(
    path: PathLike,
    images: Sequence[np.ndarray],
    titles: Sequence[str] | None = None,
    cmap: str | None = None,
    ncols: int = 3,
    figsize: tuple[float, float] | None = None,
    dpi: int = 150,
) -> Path:
    """Save a grid of images and return the path."""
    fig = show_grid(images, titles=titles, cmap=cmap, ncols=ncols, figsize=figsize)
    file = Path(path)
    file.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(file, dpi=dpi, bbox_inches="tight")
    plt.close(fig)
    return file
