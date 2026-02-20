import pandas as pd
import numpy as np

class TestTotalMemoryUsage:
    def test_returns_int(self):
        df = pd.DataFrame({"a": [1, 2, 3], "b": [4.0, 5.0, 6.0]})
        result = df.total_memory_usage()
        assert isinstance(result, (int, np.integer))

    def test_matches_sum(self):
        df = pd.DataFrame({"a": [1, 2, 3], "b": [4.0, 5.0, 6.0]})
        expected = df.memory_usage(index=True, deep=True).sum()
        result = df.total_memory_usage(deep=True)
        assert result == expected
