import pandas as pd
import numpy as np
import pytest

class TestEwmNaNParameter:
    def test_com_nan_raises_valueerror(self):
        """ewm(com=NaN) should raise ValueError, not silently compute."""
        s = pd.Series([1, 2, 3])
        with pytest.raises(ValueError, match="comass"):
            s.ewm(com=float("nan")).mean()

    def test_alpha_zero_raises_valueerror(self):
        s = pd.Series([1, 2, 3])
        with pytest.raises(ValueError, match="alpha"):
            s.ewm(alpha=0).mean()
