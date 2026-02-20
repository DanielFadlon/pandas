import pandas as pd
from io import StringIO

class TestStripBomRenamed:
    def test_method_is_renamed(self):
        from pandas.io.parsers.python_parser import PythonParser
        assert hasattr(PythonParser, "_strip_bom")
        assert not hasattr(PythonParser, "_check_for_bom")

    def test_csv_with_bom_still_works(self):
        bom = "\ufeff"
        data = bom + "col_a,col_b\n1,2\n3,4"
        result = pd.read_csv(StringIO(data), engine="python")
        assert list(result.columns) == ["col_a", "col_b"]
