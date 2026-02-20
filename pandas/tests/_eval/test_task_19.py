import pytest
from pandas.io.parsers.readers import validate_integer

class TestValidateIntegerNonFinite:
    def test_inf_raises_valueerror(self):
        with pytest.raises(ValueError):
            validate_integer("nrows", float("inf"))

    def test_neg_inf_raises_valueerror(self):
        with pytest.raises(ValueError):
            validate_integer("nrows", float("-inf"))

    def test_nan_raises_valueerror(self):
        with pytest.raises(ValueError, match="non-finite"):
            validate_integer("nrows", float("nan"))

    def test_valid_int_passes(self):
        result = validate_integer("nrows", 10)
        assert result == 10
