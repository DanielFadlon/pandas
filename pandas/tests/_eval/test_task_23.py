import pytest
import numpy as np
from pandas.core.algorithms import is_monotonic_array

class TestIsMonotonicArray:
    def test_increasing(self):
        assert is_monotonic_array(np.array([1, 2, 3, 4]))

    def test_not_increasing(self):
        assert not is_monotonic_array(np.array([1, 3, 2, 4]))

    def test_decreasing(self):
        assert is_monotonic_array(np.array([4, 3, 2, 1]), direction="decreasing")

    def test_strict_increasing(self):
        assert not is_monotonic_array(np.array([1, 2, 2, 3]), strict=True)
        assert is_monotonic_array(np.array([1, 2, 3, 4]), strict=True)

    def test_empty(self):
        assert is_monotonic_array(np.array([]))

    def test_single_element(self):
        assert is_monotonic_array(np.array([42]))
