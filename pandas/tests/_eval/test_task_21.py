import pandas as pd
import numpy as np

class TestToDictOrientSchema:
    def test_schema_basic(self):
        df = pd.DataFrame({"a": [1, 2], "b": [1.0, 2.0]})
        result = df.to_dict(orient="schema")
        assert "columns" in result

    def test_schema_nullable(self):
        df = pd.DataFrame({"a": [1, 2], "b": [1.0, np.nan]})
        result = df.to_dict(orient="schema")
        cols = {c["name"]: c for c in result["columns"]}
        assert cols["b"]["nullable"] is True
