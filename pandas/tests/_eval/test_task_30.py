import pandas as pd
import numpy as np

class TestStrToSnakeCase:
    def test_camel_case(self):
        s = pd.Series(["myVariableName", "anotherOne"])
        result = s.str.to_snake_case()
        expected = pd.Series(["my_variable_name", "another_one"])
        pd.testing.assert_series_equal(result, expected)

    def test_pascal_case(self):
        s = pd.Series(["MyVariable", "AnotherOne"])
        result = s.str.to_snake_case()
        expected = pd.Series(["my_variable", "another_one"])
        pd.testing.assert_series_equal(result, expected)

    def test_already_snake_case(self):
        s = pd.Series(["already_snake", "also_snake"])
        result = s.str.to_snake_case()
        expected = pd.Series(["already_snake", "also_snake"])
        pd.testing.assert_series_equal(result, expected)

    def test_acronym(self):
        s = pd.Series(["HTMLParser", "XMLReader"])
        result = s.str.to_snake_case()
        expected = pd.Series(["html_parser", "xml_reader"])
        pd.testing.assert_series_equal(result, expected)

    def test_nan_propagation(self):
        s = pd.Series(["camelCase", np.nan])
        result = s.str.to_snake_case()
        assert pd.isna(result.iloc[1])
