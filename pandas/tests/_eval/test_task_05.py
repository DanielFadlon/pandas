import pandas as pd
import numpy as np

class TestDescribeTimedelta:
    def test_describe_timedelta_1d_exists(self):
        from pandas.core.methods.describe import describe_timedelta_1d
        assert callable(describe_timedelta_1d)

    def test_timedelta_describe_includes_std(self):
        s = pd.Series(pd.to_timedelta(["1 day", "2 days", "3 days", "4 days"]))
        result = s.describe()
        assert "std" in result.index

    def test_timedelta_describe_count(self):
        s = pd.Series(pd.to_timedelta(["1 day", "2 days", "3 days"]))
        result = s.describe()
        assert result["count"] == 3
