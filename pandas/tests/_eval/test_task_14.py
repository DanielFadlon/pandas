import pandas as pd
import numpy as np

class TestToTimedeltaCoerceEdgeCases:
    def test_coerce_invalid_string(self):
        result = pd.to_timedelta("not_a_timedelta", errors="coerce")
        assert pd.isna(result)

    def test_coerce_empty_string(self):
        result = pd.to_timedelta("", errors="coerce")
        assert pd.isna(result)

    def test_coerce_whitespace_string(self):
        result = pd.to_timedelta("   ", errors="coerce")
        assert pd.isna(result)

    def test_coerce_series_mixed(self):
        s = pd.Series(["1 day", "invalid", "3 hours"])
        result = pd.to_timedelta(s, errors="coerce")
        assert pd.isna(result.iloc[1])
        assert not pd.isna(result.iloc[0])
