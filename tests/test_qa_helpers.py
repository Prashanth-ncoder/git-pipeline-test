import pytest

from qa_pipeline.qa_helpers import is_even


def test_zero_is_even():
    assert is_even(0) is True


def test_negative_even_is_even():
    assert is_even(-4) is True


def test_negative_odd_is_not_even():
    assert is_even(-3) is False


@pytest.mark.parametrize("n", [2, 100, 10**18])
def test_positive_evens(n):
    assert is_even(n) is True


@pytest.mark.parametrize("n", [1, 99, 10**18 + 1, -(10**18) - 1])
def test_odds(n):
    assert is_even(n) is False
