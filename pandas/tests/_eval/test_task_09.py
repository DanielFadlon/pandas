import pytest
from pandas.core.common import validate_column_names

class TestValidateColumnNames:
    def test_valid_names(self):
        validate_column_names(["a", "b", "c"])

    def test_duplicate_names_raises(self):
        with pytest.raises(ValueError, match="[Dd]uplicate"):
            validate_column_names(["a", "b", "a"])

    def test_none_name_raises(self):
        with pytest.raises(ValueError, match="[Nn]one|[Ee]mpty"):
            validate_column_names(["a", None, "b"])

    def test_empty_string_raises(self):
        with pytest.raises(ValueError, match="[Ee]mpty|[Nn]one"):
            validate_column_names(["a", "", "b"])

    def test_empty_list(self):
        validate_column_names([])
