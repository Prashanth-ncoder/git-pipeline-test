# git-pipeline-test

## Error behaviour

The calc helpers in `calc.py` validate their inputs and fail loudly. Valid
input returns the same results as before.

| Case | Error type | Message format | Example |
| --- | --- | --- | --- |
| Division by zero (divisor `0`, `-0` or `0.0`) | `ZeroDivisionError` | `divide: division by zero` | `divide(5, 0)` |
| Non-numeric argument (string, `None`, `bool`, list, dict) | `TypeError` | `<operation>: <argument> must be a finite number, got <type>` | `divide("5", 2)` |
| Non-finite argument (`NaN`, `Infinity`, `-Infinity`) | `TypeError` | `<operation>: <argument> must be a finite number, got <value>` (`<value>` is `nan`, `inf` or `-inf`) | `average([1, float("nan")])` gives `average: values element must be a finite number, got nan` |
| Integer too large to convert to a float (for example `10**400`) | `OverflowError` | `<operation>: <argument> is too large to be a finite number (overflow)` | `divide(10**400, 1)` gives `divide: numerator is too large to be a finite number (overflow)` |
| `average` given a non-list, non-tuple value (`None`, number, string, dict, generator) | `TypeError` | `average: values must be a list or tuple, got <type>` | `average(None)` |
| Result overflows to infinity from finite input | `OverflowError` | `<operation>: result is not finite (overflow)` | `discount(sys.float_info.max, 1000)` |

Argument names in messages: `divide` uses `numerator` and `divisor`,
`discount` uses `price` and `percent`, and `average` uses `values element`
for each list item.

Strings are rejected, not converted: `discount(100, "10")` raises
`TypeError: discount: percent must be a finite number, got str`. Type checks
are exact: only `int` and `float` are accepted, so float subclasses such as
`numpy.float64` are rejected too.

`average` averages a list whose plain sum overflows (for example
`[sys.float_info.max, sys.float_info.max]`) by summing element by element, so
it still returns a finite mean.

Valid input (finite `int` or `float`, including negative, decimal, `-0.0`,
`sys.float_info.max` and the smallest positive float) returns normal results,
for example `divide(7, 2) == 3.5`.
