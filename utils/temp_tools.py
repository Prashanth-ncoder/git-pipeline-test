"""Temperature conversion helpers (standard library only)."""


def _check_number(value):
    """Raise TypeError unless value is an int or float (bool is rejected)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"expected a number, got {type(value).__name__}")


def c_to_f(celsius):
    """Convert degrees Celsius to degrees Fahrenheit."""
    _check_number(celsius)
    return celsius * 9 / 5 + 32.0


def f_to_c(fahrenheit):
    """Convert degrees Fahrenheit to degrees Celsius."""
    _check_number(fahrenheit)
    return (fahrenheit - 32.0) * 5 / 9
