import pandas as pd
import pytest

class TestSampleWeightsErrorMessage:
    def test_negative_weights_error_message(self):
        df = pd.DataFrame({"a": [1, 2, 3]})
        with pytest.raises(ValueError, match="weight vector may not include negative values"):
            df.sample(n=1, weights=[-1, 0, 1])
