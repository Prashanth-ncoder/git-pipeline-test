"""Small helper module for the non-Salesforce review test."""

import math


def _require_finite_number(operation, name, value):
    """Raise TypeError unless value is a finite int or float (not bool).

    Strings, None, bool, NaN, Infinity and other types are rejected, never
    coerced. The message names the operation and the argument.
    """
    if type(value) not in (int, float):
        raise TypeError(
            f"{operation}: {name} must be a finite number, got {type(value).__name__}"
        )
    if isinstance(value, float) and not math.isfinite(value):
        raise TypeError(f"{operation}: {name} must be a finite number, got {value}")
    if isinstance(value, int):
        try:
            float(value)
        except OverflowError:
            raise OverflowError(
                f"{operation}: {name} is too large to be a finite number (overflow)"
            ) from None


def _require_finite_result(operation, result):
    """Raise OverflowError naming the operation if result is not finite."""
    if isinstance(result, float) and not math.isfinite(result):
        raise OverflowError(f"{operation}: result is not finite (overflow)")
    return result


def divide(numerator, divisor):
    """Return numerator / divisor.

    Raises TypeError for non-finite or non-numeric arguments,
    ZeroDivisionError whose message names the operation when the divisor is
    0 (including -0 and 0.0), and OverflowError when the result overflows.
    """
    _require_finite_number("divide", "numerator", numerator)
    _require_finite_number("divide", "divisor", divisor)
    if divisor == 0:
        raise ZeroDivisionError("divide: division by zero")
    return _require_finite_result("divide", numerator / divisor)


def average(values):
    """Return the mean of a list of numbers.

    An empty list returns 0. Raises TypeError if values is not a list or
    tuple, or if any element is not a finite number. A list whose sum
    overflows is averaged element by element, so finite input still gives a
    finite mean.
    """
    if not isinstance(values, (list, tuple)):
        raise TypeError(
            f"average: values must be a list or tuple, got {type(values).__name__}"
        )
    if len(values) == 0:
        return 0
    for value in values:
        _require_finite_number("average", "values element", value)
    count = len(values)
    try:
        # sum() of huge ints and int/int division stay exact, so an int sum
        # beyond the float range still gives a finite mean.
        mean = sum(values) / count
    except OverflowError:
        mean = None
    if mean is not None and math.isfinite(mean):
        return mean
    return _require_finite_result(
        "average", sum(value / count for value in values)
    )


def discount(price, percent):
    """Return the price after a percent discount.

    Raises TypeError if price or percent is not a finite number, and
    OverflowError if the result overflows.
    """
    _require_finite_number("discount", "price", price)
    _require_finite_number("discount", "percent", percent)
    # price / 100 first, so price * percent does not overflow before the result
    # is checked (for example discount(sys.float_info.max, 100) is 0.0).
    return _require_finite_result("discount", price - (price / 100) * percent)
