"""Tests for grayscale conversion."""

import numpy as np
import pytest

from cvlab.color import to_grayscale


def test_weighted_grayscale_known_values():
    rgb = np.array([[[255, 0, 0], [0, 255, 0], [0, 0, 255]]], dtype=np.uint8)
    gray = to_grayscale(rgb, "weighted")
    assert gray.shape == (1, 3)
    assert gray.dtype == np.uint8
    assert gray.tolist() == [[76, 149, 29]]


def test_average_grayscale_known_values():
    rgb = np.array([[[255, 0, 0], [0, 255, 0], [0, 0, 255]]], dtype=np.uint8)
    gray = to_grayscale(rgb, "average")
    assert gray.tolist() == [[85, 85, 85]]


def test_lightness_grayscale_known_values():
    rgb = np.array([[[255, 0, 0], [0, 255, 0], [0, 0, 255]]], dtype=np.uint8)
    gray = to_grayscale(rgb, "lightness")
    assert gray.tolist() == [[127, 127, 127]]


def test_grayscale_input_is_returned_as_copy():
    image = np.zeros((2, 3), dtype=np.uint8)
    gray = to_grayscale(image)
    assert gray.shape == (2, 3)
    assert gray.dtype == np.uint8


def test_unknown_method_raises():
    with pytest.raises(ValueError, match="Unknown method"):
        to_grayscale(np.zeros((2, 2, 3), dtype=np.uint8), "magic")
