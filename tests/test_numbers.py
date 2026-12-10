import pytest

from qa_pipeline import is_odd


@pytest.mark.parametrize("n", [1, 3, 7, 99, -1, -3, -101])
def test_odd_numbers_are_odd(n):
    assert is_odd(n) is True


@pytest.mark.parametrize("n", [0, 2, 4, 100, -2, -4, -100])
def test_even_numbers_are_not_odd(n):
    assert is_odd(n) is False


def test_spec_examples():
    # AC-1: is_odd(3) is True, is_odd(4) is False
    assert is_odd(3) is True
    assert is_odd(4) is False
    # AC-2: is_odd(0) is False, negative odd numbers work
    assert is_odd(0) is False
    assert is_odd(-3) is True


def test_large_integers():
    assert is_odd(10**30 + 1) is True
    assert is_odd(10**30) is False
    assert is_odd(-(10**30) - 1) is True


def test_volume_matches_parity_over_range():
    assert all(is_odd(n) is bool(n & 1) for n in range(-5000, 5001))
