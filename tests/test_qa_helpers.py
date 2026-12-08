import pytest

from qa_helpers import is_even


def test_two_is_even():
    assert is_even(2) is True


def test_three_is_not_even():
    assert is_even(3) is False


@pytest.mark.parametrize("n", [0, -2, -100, 10**30])
def test_even_boundaries(n):
    assert is_even(n) is True


@pytest.mark.parametrize("n", [1, -1, -3, 10**30 + 1])
def test_odd_boundaries(n):
    assert is_even(n) is False


def test_many_values_match_parity():
    assert all(is_even(n) == (n % 2 == 0) for n in range(-5000, 5000))
