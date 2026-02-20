import pandas as pd
import numpy as np

class TestNlargestAllNaN:
    def test_nlargest_all_nan(self):
        s = pd.Series([np.nan, np.nan, np.nan])
        result = s.nlargest(2)
        assert len(result) == 2
        assert result.isna().all()

    def test_nsmallest_all_nan(self):
        s = pd.Series([np.nan, np.nan, np.nan])
        result = s.nsmallest(2)
        assert len(result) == 2
        assert result.isna().all()
