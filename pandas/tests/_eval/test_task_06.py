import pandas as pd
import numpy as np
import pytest

class TestMergeAsofToleranceValidation:
    def test_nan_tolerance_raises(self):
        """NaN tolerance should raise MergeError."""
        left = pd.DataFrame({"a": [1, 5, 10], "v": [1, 2, 3]})
        right = pd.DataFrame({"a": [1, 3, 7], "v": [4, 5, 6]})
        with pytest.raises(pd.errors.MergeError, match="[Tt]olerance"):
            pd.merge_asof(left, right, on="a", tolerance=float("nan"))

    def test_negative_tolerance_raises(self):
        left = pd.DataFrame({"a": [1, 5, 10], "v": [1, 2, 3]})
        right = pd.DataFrame({"a": [1, 3, 7], "v": [4, 5, 6]})
        with pytest.raises(pd.errors.MergeError, match="[Tt]olerance"):
            pd.merge_asof(left, right, on="a", tolerance=-1)
