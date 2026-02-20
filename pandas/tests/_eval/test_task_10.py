import pandas as pd
import numpy as np

class TestStrRemovePrefixSuffix:
    def test_removeprefix_basic(self):
        s = pd.Series(["foo_bar", "foo_baz", "other"])
        result = s.str.removeprefix("foo_")
        expected = pd.Series(["bar", "baz", "other"])
        pd.testing.assert_series_equal(result, expected)

    def test_removesuffix_basic(self):
        s = pd.Series(["file.txt", "doc.txt", "image.png"])
        result = s.str.removesuffix(".txt")
        expected = pd.Series(["file", "doc", "image.png"])
        pd.testing.assert_series_equal(result, expected)

    def test_removeprefix_nan_propagation(self):
        s = pd.Series(["foo_bar", np.nan, "foo_baz"])
        result = s.str.removeprefix("foo_")
        assert pd.isna(result.iloc[1])

    def test_removesuffix_no_match(self):
        s = pd.Series(["hello", "world"])
        result = s.str.removesuffix("xyz")
        expected = pd.Series(["hello", "world"])
        pd.testing.assert_series_equal(result, expected)

    def test_removeprefix_nullable_string(self):
        s = pd.Series(["foo_bar", pd.NA], dtype="string")
        result = s.str.removeprefix("foo_")
        assert pd.isna(result.iloc[1])
        assert result.iloc[0] == "bar"
