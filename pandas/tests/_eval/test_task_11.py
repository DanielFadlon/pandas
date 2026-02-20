import pytest
from pandas.io.formats.format import format_bytes

class TestFormatBytes:
    def test_bytes(self):
        assert format_bytes(500) == "500.0 B"

    def test_kilobytes(self):
        assert format_bytes(1024) == "1.0 KB"

    def test_megabytes(self):
        assert format_bytes(1048576) == "1.0 MB"

    def test_gigabytes(self):
        assert format_bytes(1073741824) == "1.0 GB"

    def test_terabytes(self):
        assert format_bytes(1099511627776) == "1.0 TB"

    def test_zero(self):
        assert format_bytes(0) == "0.0 B"
