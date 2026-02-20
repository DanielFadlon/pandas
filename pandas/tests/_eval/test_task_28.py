import pandas as pd
import numpy as np
import pytest
from pandas.core.common import coalesce

class TestCoalesce:
    def test_basic(self):
        s1 = pd.Series([1, np.nan, 3])
        s2 = pd.Series([10, 20, np.nan])
        result = coalesce(s1, s2)
        assert result.iloc[0] == 1
        assert result.iloc[1] == 20
        assert result.iloc[2] == 3

    def test_all_nan(self):
        s1 = pd.Series([np.nan, np.nan])
        s2 = pd.Series([np.nan, np.nan])
        result = coalesce(s1, s2)
        assert result.isna().all()

    def test_length_mismatch(self):
        s1 = pd.Series([1, 2])
        s2 = pd.Series([1, 2, 3])
        with pytest.raises(ValueError, match="[Ll]ength|same"):
            coalesce(s1, s2)

    def test_single_series(self):
        s = pd.Series([1, np.nan, 3])
        result = coalesce(s)
        pd.testing.assert_series_equal(result, s)
