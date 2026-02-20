import pandas as pd
import pytest
from io import StringIO

class TestBomMissingQuote:
    def test_bom_with_opening_quote_no_closing(self):
        """BOM followed by opening quote but no closing quote should not crash."""
        bom = "\ufeff"
        data = bom + '"col_a,col_b\n1,2\n3,4'
        result = pd.read_csv(StringIO(data), engine="python", quotechar='"')
        assert len(result) >= 1
