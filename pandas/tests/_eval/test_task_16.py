import pandas as pd
from pandas.core.reshape.melt import ensure_list_vars

class TestEnsureListVarsRefactored:
    def test_none_returns_empty(self):
        assert ensure_list_vars(None, "test", pd.Index(["a"])) == []

    def test_scalar_returns_list(self):
        assert ensure_list_vars("a", "test", pd.Index(["a", "b"])) == ["a"]

    def test_list_returns_list(self):
        assert ensure_list_vars(["a", "b"], "test", pd.Index(["a", "b"])) == ["a", "b"]
