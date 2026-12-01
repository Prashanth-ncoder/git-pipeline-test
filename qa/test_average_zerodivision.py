import math

import pytest

from calc import average


# Criterion 1: average([]) raises ZeroDivisionError and returns no value
def test_average_empty_list_raises_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        average([])


def test_average_empty_list_returns_no_value():
    try:
        result = average([])
    except ZeroDivisionError:
        result = None
    assert result is None


# Criterion 2: no fallback in code (empty input does not return 0 or any default)
def test_average_empty_list_has_no_fallback_value():
    with pytest.raises(ZeroDivisionError):
        average([])
    with pytest.raises(ZeroDivisionError):
        average(())


# Criterion 3: boundary - single element shown as float
def test_average_single_element_returns_float():
    result = average([5])
    assert result == 5.0
    assert isinstance(result, float)


def test_average_single_zero_element():
    assert average([0]) == 0.0


def test_average_single_negative_element():
    assert average([-7]) == -7.0


# Negative and volume cases
def test_average_two_elements_mixed_sign():
    assert average([-2, 2]) == 0.0


def test_average_float_inputs():
    assert math.isclose(average([1.5, 2.5]), 2.0)


def test_average_large_list_volume():
    values = list(range(1, 100001))
    assert math.isclose(average(values), 50000.5)


def test_average_large_constant_list_volume():
    values = [3] * 100000
    assert average(values) == 3.0


def test_average_very_large_values_no_overflow():
    values = [10**18, 10**18]
    assert average(values) == 10**18
