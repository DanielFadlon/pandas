import pandas as pd
import numpy as np

class TestDescribeDocstringSync:
    def test_numeric_describe_output_format(self):
        s = pd.Series([1, 2, 3, 4, 5])
        result = s.describe()
        expected_index = ["count", "mean", "std", "min", "25%", "50%", "75%", "max"]
        assert list(result.index) == expected_index

    def test_bool_describe_output(self):
        s = pd.Series([True, False, True, True])
        result = s.describe()
        assert "count" in result.index
        assert "freq" in result.index

    def test_datetime_describe_output(self):
        s = pd.Series(pd.to_datetime(["2021-01-01", "2021-01-02", "2021-01-03"]))
        result = s.describe()
        assert "count" in result.index
        assert "mean" in result.index
