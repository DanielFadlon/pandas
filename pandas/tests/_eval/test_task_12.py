import pandas as pd

class TestToDictOrientDtypes:
    def test_orient_dtypes_basic(self):
        df = pd.DataFrame({"a": [1, 2], "b": [1.0, 2.0]})
        result = df.to_dict(orient="dtypes")
        assert isinstance(result, dict)
        assert "a" in result
        assert "b" in result

    def test_orient_dtypes_values(self):
        df = pd.DataFrame({"a": [1, 2], "b": [1.0, 2.0]})
        result = df.to_dict(orient="dtypes")
        for v in result.values():
            assert isinstance(v, str)

    def test_orient_dtypes_empty(self):
        df = pd.DataFrame()
        result = df.to_dict(orient="dtypes")
        assert result == {}
