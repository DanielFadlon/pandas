import pandas as pd
import numpy as np

class TestStylerHighlightOutliers:
    def test_method_exists(self):
        df = pd.DataFrame({"a": [1, 2, 3, 100]})
        assert hasattr(df.style, "highlight_outliers")

    def test_basic_call(self):
        df = pd.DataFrame({"a": [1, 2, 3, 4, 5, 100]})
        result = df.style.highlight_outliers()
        assert result is not None
