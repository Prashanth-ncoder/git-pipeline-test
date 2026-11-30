"""Small helper module for the non-Salesforce review test."""


def divide(numerator, divisor):
    """Return numerator / divisor.

    Raises ZeroDivisionError whose message names the operation when the
    divisor is 0 (including -0 and 0.0).
    """
    if divisor == 0:
        raise ZeroDivisionError("divide: division by zero")
    return numerator / divisor


def average(values):
    """Return the mean of a list of numbers.

    An empty list returns 0.
    """
    if len(values) == 0:
        return 0
    return divide(sum(values), len(values))


def discount(price, percent):
    """Return the price after a percent discount."""
    return price - price * percent / 100
