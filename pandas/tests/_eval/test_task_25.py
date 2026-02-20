import pandas as pd
from pandas.io.formats.format import format_dtypes

class TestFormatDtypes:
    def test_basic(self):
        df = pd.DataFrame({"a": [1], "b": [1.0], "c": ["x"]})
        result = format_dtypes(df)
        assert isinstance(result, str)
        assert "a" in result

    def test_groups_by_dtype(self):
        df = pd.DataFrame({"a": [1], "b": [2], "c": [1.0]})
        result = format_dtypes(df)
        lines = result.strip().split("\n")
        assert len(lines) >= 2

    def test_empty_df(self):
        df = pd.DataFrame()
        result = format_dtypes(df)
        assert result == ""
