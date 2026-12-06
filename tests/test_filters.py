"""Tests for convolution and kernels."""

import numpy as np
import pytest

from cvlab.filters import box_kernel, convolve2d, correlate2d, gaussian_kernel


def test_identity_kernel_returns_input():
    image = np.arange(9, dtype=np.float32).reshape(3, 3)
    kernel = np.zeros((3, 3), dtype=np.float32)
    kernel[1, 1] = 1.0

    np.testing.assert_allclose(correlate2d(image, kernel), image)
    np.testing.assert_allclose(convolve2d(image, kernel), image)


def test_box_kernel_preserves_constant_image():
    image = np.full((5, 5), 7.0, dtype=np.float32)
    result = correlate2d(image, box_kernel(3))
    np.testing.assert_allclose(result, 7.0)


def test_valid_padding_shape():
    image = np.zeros((5, 5), dtype=np.float32)
    result = correlate2d(image, box_kernel(3), padding="valid")
    assert result.shape == (3, 3)


def test_even_kernel_is_rejected():
    with pytest.raises(ValueError, match="odd"):
        correlate2d(np.zeros((5, 5)), np.ones((2, 2)))


def test_gaussian_kernel_is_normalised():
    kernel = gaussian_kernel(5)
    assert kernel.shape == (5, 5)
    assert kernel.sum() == pytest.approx(1.0)
    assert kernel[2, 2] == kernel.max()


def test_colour_image_is_filtered_per_channel():
    image = np.ones((4, 4, 3), dtype=np.float32)
    result = correlate2d(image, box_kernel(3))
    assert result.shape == image.shape
    np.testing.assert_allclose(result, 1.0)
