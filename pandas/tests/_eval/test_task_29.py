import pandas as pd
import numpy as np

class TestGetDummiesNormalize:
    def test_normalize_sums_to_one(self):
        result = pd.get_dummies(pd.Series(["a", "b", "a"]), normalize=True)
        row_sums = result.sum(axis=1)
        np.testing.assert_allclose(row_sums, 1.0)

    def test_normalize_values_are_floats(self):
        result = pd.get_dummies(pd.Series(["a", "b"]), normalize=True)
        assert result.dtypes.apply(lambda d: d.kind == "f").all()
