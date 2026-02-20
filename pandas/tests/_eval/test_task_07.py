import pandas as pd
import numpy as np
import pytest

class TestInterpolateTimeValidation:
    def test_time_method_on_int_index_raises_with_context(self):
        """interpolate(method='time') should raise with descriptive message."""
        s = pd.Series([1.0, np.nan, 3.0], index=[0, 1, 2])
        with pytest.raises(ValueError, match="method='time' requires a DatetimeIndex"):
            s.interpolate(method="time")

    def test_time_method_on_datetime_index_works(self):
        idx = pd.date_range("2021-01-01", periods=3)
        s = pd.Series([1.0, np.nan, 3.0], index=idx)
        result = s.interpolate(method="time")
        assert not result.isna().any()
