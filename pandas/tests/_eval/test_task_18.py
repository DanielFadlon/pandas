import pytest
from pandas.core.reshape.merge import _validate_tolerance
import numpy as np

class TestValidateToleranceExtracted:
    def test_function_exists(self):
        assert callable(_validate_tolerance)

    def test_valid_int_tolerance(self):
        _validate_tolerance(5, np.dtype("int64"))

    def test_none_tolerance(self):
        _validate_tolerance(None, np.dtype("int64"))
