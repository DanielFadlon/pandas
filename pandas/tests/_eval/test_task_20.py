import pandas as pd
import numpy as np

class TestDescribeDocstringSync:
    def test_numeric_describe_output_format(self):
        s = pd.Series([1, 2, 3, 4, 5])
        result = s.describe()
        expected_index = ["count", "mean", "std", "min", "25%", "50%", "75%", "max"]
        assert list(result.index) == expected_index

    def test_object_describe_output(self):
        s = pd.Series(["a", "b", "a", "c"])
        result = s.describe()
        assert "count" in result.index
        assert "unique" in result.index
        assert "top" in result.index
        assert "freq" in result.index
