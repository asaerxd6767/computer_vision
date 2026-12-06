"""Tests for image quality metrics."""

import numpy as np

from cvlab.metrics import mse, psnr, ssim


def test_mse_of_identical_images_is_zero():
    image = np.zeros((4, 4), dtype=np.uint8)
    assert mse(image, image) == 0.0


def test_mse_known_value():
    a = np.zeros((2, 2), dtype=np.uint8)
    b = np.full((2, 2), 2, dtype=np.uint8)
    assert mse(a, b) == 4.0


def test_psnr_of_identical_images_is_infinite():
    image = np.zeros((4, 4), dtype=np.uint8)
    assert psnr(image, image) == float("inf")


def test_ssim_of_identical_images_is_one():
    image = np.arange(64, dtype=np.uint8).reshape(8, 8)
    assert ssim(image, image, data_range=255) == 1.0
