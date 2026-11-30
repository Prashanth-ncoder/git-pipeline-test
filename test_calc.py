import math
import sys

import pytest

from calc import average, discount, divide


def test_average():
    assert average([2, 4]) == 3


def test_average_empty_list_returns_zero():
    assert average([]) == 0


def test_average_single_element():
    assert average([10]) == 10


def test_average_single_zero_element():
    assert average([0]) == 0


def test_average_volume_large_list():
    values = list(range(100_000))
    assert average(values) == 49999.5


def test_average_non_numeric_still_raises_type_error():
    # Non-numeric input is out of scope for QT-14; it keeps its current behaviour.
    import pytest

    with pytest.raises(TypeError):
        average(["a", "b"])


def test_discount():
    assert discount(100, 10) == 90


# QT-24: division by zero raises a named error.
def test_divide_by_zero_raises_named_zero_division_error():
    with pytest.raises(ZeroDivisionError, match="divide"):
        divide(5, 0)


def test_divide_zero_by_zero_raises_named_zero_division_error():
    with pytest.raises(ZeroDivisionError, match="divide"):
        divide(0, 0)


def test_divide_by_negative_zero_raises_named_zero_division_error():
    with pytest.raises(ZeroDivisionError, match="divide"):
        divide(5, -0.0)


# QT-24: non-numeric and non-finite input is rejected, never coerced.
@pytest.mark.parametrize(
    "bad",
    ["5", None, True, False, [1], {"a": 1}, float("nan"), float("inf"), float("-inf")],
)
def test_divide_rejects_non_finite_or_non_numeric_argument(bad):
    with pytest.raises(TypeError, match="divide"):
        divide(bad, 2)
    with pytest.raises(TypeError, match="divide"):
        divide(2, bad)


def test_average_rejects_non_numeric_element_and_names_operation():
    with pytest.raises(TypeError, match="average"):
        average([1, "5"])


def test_average_rejects_nan_element():
    with pytest.raises(TypeError, match="average"):
        average([1, float("nan")])


def test_discount_rejects_string_percent():
    with pytest.raises(TypeError, match="discount"):
        discount(100, "10")


def test_discount_rejects_infinite_price():
    with pytest.raises(TypeError, match="discount"):
        discount(float("inf"), 10)


# QT-24: valid input is unchanged, including boundary values.
def test_divide_negative_and_decimal_inputs_unchanged():
    assert divide(-9, 3) == -3
    assert divide(7, 2) == 3.5
    assert divide(-7.5, -2.5) == 3.0


def test_divide_negative_zero_dividend_unchanged():
    result = divide(-0.0, 5)
    assert result == 0
    assert math.copysign(1.0, result) == -1.0


def test_divide_max_float_boundary_accepted():
    assert divide(sys.float_info.max, 1) == sys.float_info.max


def test_divide_min_positive_float_boundary_accepted():
    assert divide(sys.float_info.min * sys.float_info.epsilon, 1) == 5e-324
