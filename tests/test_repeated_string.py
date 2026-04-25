import pytest

from src.repeated_string import repeated_string


@pytest.mark.parametrize(
    "s, n, expected", [("aba", 10, 7), ("a", 1000000000000, 1000000000000)]
)
def test_happy_repeated_string(s, n, expected):
    assert repeated_string(s, n) == expected
