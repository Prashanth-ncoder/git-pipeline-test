"""Small helper module for the non-Salesforce review test."""

import math


def _require_finite_number(operation, name, value):
    """Raise TypeError unless value is a finite int or float (not bool).

    Strings, None, bool, NaN, Infinity and other types are rejected, never
    coerced. The message names the operation and the argument.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(
            f"{operation}: {name} must be a finite number, got {type(value).__name__}"
        )
    if isinstance(value, float) and not math.isfinite(value):
        raise TypeError(f"{operation}: {name} must be a finite number, got {value}")


def divide(numerator, divisor):
    """Return numerator / divisor.

    Raises TypeError for non-finite or non-numeric arguments and
    ZeroDivisionError whose message names the operation when the divisor is
    0 (including -0 and 0.0).
    """
    _require_finite_number("divide", "numerator", numerator)
    _require_finite_number("divide", "divisor", divisor)
    if divisor == 0:
        raise ZeroDivisionError("divide: division by zero")
    return numerator / divisor


def average(values):
    """Return the mean of a list of numbers.

    An empty list returns 0. Raises TypeError if any element is not a finite
    number.
    """
    if len(values) == 0:
        return 0
    for value in values:
        _require_finite_number("average", "values element", value)
    return divide(sum(values), len(values))


def discount(price, percent):
    """Return the price after a percent discount.

    Raises TypeError if price or percent is not a finite number.
    """
    _require_finite_number("discount", "price", price)
    _require_finite_number("discount", "percent", percent)
    return price - price * percent / 100
