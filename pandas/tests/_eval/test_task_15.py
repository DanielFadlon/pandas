import pandas as pd
import numpy as np
from pandas.core.methods.describe import DESCRIBE_DISPATCH

class TestDescribeDtypeDispatch:
    def test_dispatch_dict_exists(self):
        assert isinstance(DESCRIBE_DISPATCH, dict)

    def test_bool_in_dispatch(self):
        assert "bool" in DESCRIBE_DISPATCH

    def test_numeric_in_dispatch(self):
        assert "numeric" in DESCRIBE_DISPATCH

    def test_datetime_in_dispatch(self):
        assert "datetime" in DESCRIBE_DISPATCH
