"""Tests for the dtype and range helpers."""

import numpy as np
import pytest

from cvlab.io import to_float01, to_uint8


def test_to_uint8_scales_unit_float():
    image = np.array([0.0, 0.5, 1.0], dtype=np.float32)
    result = to_uint8(image)
    assert result.dtype == np.uint8
    assert result.tolist() == [0, 127, 255]


def test_to_uint8_clips_out_of_range():
    image = np.array([-10.0, 0.0, 255.0, 300.0], dtype=np.float32)
    result = to_uint8(image)
    assert result.tolist() == [0, 0, 255, 255]


def test_to_float01_divides_uint8():
    image = np.array([0, 128, 255], dtype=np.uint8)
    result = to_float01(image)
    assert result.dtype == np.float32
    np.testing.assert_allclose(result, [0.0, 128 / 255, 1.0])


def test_to_float01_scales_large_float():
    image = np.array([0.0, 255.0], dtype=np.float32)
    np.testing.assert_allclose(to_float01(image), [0.0, 1.0])


def test_load_image_missing_file_raises():
    from cvlab.io import load_image

    with pytest.raises(FileNotFoundError):
        load_image("does-not-exist.png")
