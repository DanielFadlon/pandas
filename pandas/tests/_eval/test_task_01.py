import pandas as pd
import numpy as np

class TestToNumericEmptyUnsignedDowncast:
    def test_empty_series_unsigned_downcast_dtype(self):
        """Empty series with downcast='unsigned' should return uint8 dtype."""
        result = pd.to_numeric(pd.Series([], dtype="float64"), downcast="unsigned")
        assert result.dtype == np.uint8

    def test_empty_series_signed_downcast_dtype(self):
        result = pd.to_numeric(pd.Series([], dtype="float64"), downcast="signed")
        assert result.dtype == np.int8

    def test_empty_series_float_downcast_dtype(self):
        result = pd.to_numeric(pd.Series([], dtype="float64"), downcast="float")
        assert result.dtype == np.float32
