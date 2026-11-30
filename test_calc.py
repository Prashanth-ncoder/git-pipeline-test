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


def test_average_non_numeric_raises_type_error_naming_operation():
    with pytest.raises(TypeError, match="^average: values element"):
        average(["a", "b"])


def test_average_non_list_raises_named_type_error():
    for bad in (None, 5, "", {}, (x for x in [1])):
        with pytest.raises(TypeError, match="^average: values must be a list or tuple"):
            average(bad)


def test_average_overflowing_sum_still_returns_finite_mean():
    big = sys.float_info.max
    assert average([big, big]) == big


def test_discount():
    assert discount(100, 10) == 90


# Division by zero raises a named ZeroDivisionError.
def test_divide_by_zero_raises_named_zero_division_error():
    with pytest.raises(ZeroDivisionError, match="^divide: division by zero$"):
        divide(5, 0)


def test_divide_zero_by_zero_raises_named_zero_division_error():
    with pytest.raises(ZeroDivisionError, match="^divide: division by zero$"):
        divide(0, 0)


def test_divide_by_negative_zero_raises_named_zero_division_error():
    with pytest.raises(ZeroDivisionError, match="^divide: division by zero$"):
        divide(5, -0.0)


def test_divide_by_float_zero_raises_named_zero_division_error():
    with pytest.raises(ZeroDivisionError, match="^divide: division by zero$"):
        divide(5, 0.0)


# Non-numeric and non-finite input is rejected, never coerced.
@pytest.mark.parametrize(
    "bad",
    ["5", None, True, False, [1], {"a": 1}, float("nan"), float("inf"), float("-inf")],
)
def test_divide_rejects_non_finite_or_non_numeric_argument(bad):
    with pytest.raises(TypeError, match="^divide: numerator must be a finite number"):
        divide(bad, 2)
    with pytest.raises(TypeError, match="^divide: divisor must be a finite number"):
        divide(2, bad)


@pytest.mark.parametrize(
    "bad", ["5", None, True, float("nan"), float("inf"), float("-inf")]
)
def test_average_rejects_non_finite_or_non_numeric_element(bad):
    with pytest.raises(
        TypeError, match="^average: values element must be a finite number"
    ):
        average([1, bad])


@pytest.mark.parametrize(
    "bad", ["5", None, True, float("nan"), float("inf"), float("-inf")]
)
def test_discount_rejects_non_finite_or_non_numeric_argument(bad):
    with pytest.raises(TypeError, match="^discount: price must be a finite number"):
        discount(bad, 10)
    with pytest.raises(TypeError, match="^discount: percent must be a finite number"):
        discount(100, bad)


def test_discount_rejects_string_percent():
    with pytest.raises(TypeError, match="^discount: percent must be a finite number"):
        discount(100, "10")


def test_discount_rejects_infinite_price():
    with pytest.raises(TypeError, match="^discount: price must be a finite number"):
        discount(float("inf"), 10)


# Valid input is unchanged, including boundary values.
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


def test_divide_smallest_subnormal_accepted():
    assert divide(5e-324, 1) == 5e-324


def test_divide_by_max_float_divisor_accepted():
    assert divide(5, sys.float_info.max) == 5 / sys.float_info.max


def test_divide_by_smallest_subnormal_overflows_named():
    with pytest.raises(OverflowError, match="^divide: result is not finite"):
        divide(1, 5e-324)


def test_divide_huge_int_numerator_raises_named_overflow_error():
    with pytest.raises(OverflowError, match="^divide: numerator is too large"):
        divide(10**400, 1)


def test_average_huge_int_element_raises_named_overflow_error():
    with pytest.raises(OverflowError, match="^average: values element is too large"):
        average([10**400, 1])


def test_discount_huge_int_raises_named_overflow_error():
    with pytest.raises(OverflowError, match="^discount: price is too large"):
        discount(10**400, 1)


def test_discount_boundary_small_values_unchanged():
    assert discount(0, 50) == 0
    assert discount(1, 0) == 1


def test_discount_negative_percent_increases_price():
    assert discount(200, -10) == 220


def test_discount_decimal_percent_unchanged():
    assert discount(100, 12.5) == 87.5


def test_average_negative_values_unchanged():
    assert average([-2, 2]) == 0


# Overflow of a finite input raises a named OverflowError, never inf.
def test_divide_overflow_raises_named_overflow_error():
    with pytest.raises(OverflowError, match="^divide: result is not finite"):
        divide(sys.float_info.max, 1e-308)


def test_discount_overflow_raises_named_overflow_error():
    with pytest.raises(OverflowError, match="^discount: result is not finite"):
        discount(sys.float_info.max, 1000)


# Volume cases: large inputs keep the named errors and finite results.
def test_average_volume_large_list_of_floats():
    values = [i * 0.5 for i in range(100_000)]
    assert average(values) == pytest.approx(24999.75)


def test_average_volume_rejects_bad_element_late_in_list():
    values = list(range(100_000)) + ["x"]
    with pytest.raises(
        TypeError, match="^average: values element must be a finite number"
    ):
        average(values)


def test_divide_volume_many_calls_stay_consistent():
    results = [divide(i, 4) for i in range(1, 10_001)]
    assert results[0] == 0.25
    assert results[-1] == 2500.0


# Review fixes: an int sum beyond the float range still gives a finite mean.
def test_average_int_sum_beyond_float_range_gives_finite_mean():
    assert average([10**308, 10**308]) == 1e308


def test_average_float_sum_overflow_uses_element_wise_mean():
    assert average([sys.float_info.max, sys.float_info.max]) == sys.float_info.max


# Review fixes: an intermediate overflow must not reject a finite result.
def test_discount_int_operands_overflow_raises_named_error():
    with pytest.raises(OverflowError, match="^discount: result is not finite"):
        discount(10**300, 10**300)


def test_discount_max_float_price_full_discount_is_zero():
    assert discount(sys.float_info.max, 100) == 0.0


def test_discount_large_price_half_discount_is_finite():
    assert discount(1e308, 50) == 5e307


# Review fixes: zero dividend with every zero divisor raises ZeroDivisionError.
@pytest.mark.parametrize("divisor", [0, -0.0, 0.0])
def test_divide_zero_dividend_zero_divisor_raises_zero_division(divisor):
    with pytest.raises(ZeroDivisionError, match="^divide: division by zero$"):
        divide(0, divisor)


# Review fixes: a smallest-subnormal divisor returns a result when the quotient is finite.
def test_divide_smallest_subnormal_divisor_returns_finite_result():
    assert divide(5e-324, 5e-324) == 1.0
