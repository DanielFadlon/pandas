import pandas as pd

class TestGroupByDescribePercentiles:
    def test_describe_default(self):
        df = pd.DataFrame({"key": ["a", "a", "b", "b"], "val": [1, 2, 3, 4]})
        result = df.groupby("key")["val"].describe()
        assert "50%" in result.columns

    def test_describe_custom_percentiles(self):
        df = pd.DataFrame({"key": ["a", "a", "b", "b"], "val": [1, 2, 3, 4]})
        result = df.groupby("key")["val"].describe(percentiles=[0.1, 0.9])
        assert "10%" in result.columns
        assert "90%" in result.columns
