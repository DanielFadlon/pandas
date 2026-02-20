import pandas as pd
import numpy as np

class TestCutErrorsCoerce:
    def test_coerce_out_of_bounds(self):
        result = pd.cut([1, 10, 3], bins=[0, 2, 5], errors="coerce")
        assert pd.isna(result[1])
        assert not pd.isna(result[0])

    def test_default_still_works(self):
        result = pd.cut([1, 2, 3, 4, 5], bins=[0, 2, 4, 6])
        assert len(result) == 5
