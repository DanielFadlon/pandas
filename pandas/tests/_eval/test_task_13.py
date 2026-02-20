import pandas as pd

class TestGetDummiesObserved:
    def test_observed_true_drops_unobserved(self):
        cat = pd.Categorical(["a", "b", "a"], categories=["a", "b", "c"])
        s = pd.Series(cat)
        result = pd.get_dummies(s, observed=True)
        assert "c" not in result.columns
        assert "a" in result.columns
        assert "b" in result.columns

    def test_observed_false_keeps_all(self):
        cat = pd.Categorical(["a", "b", "a"], categories=["a", "b", "c"])
        s = pd.Series(cat)
        result = pd.get_dummies(s, observed=False)
        assert "c" in result.columns
