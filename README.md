# git-pipeline-test

## Error behaviour

The calc helpers in `calc.py` validate their inputs and fail loudly. Valid
input returns the same results as before.

| Case | Error type | Message format | Example |
| --- | --- | --- | --- |
| Division by zero (divisor `0`, `-0` or `0.0`) | `ZeroDivisionError` | `divide: division by zero` | `divide(5, 0)` |
| Non-numeric argument (string, `None`, `bool`, list, dict) | `TypeError` | `<operation>: <argument> must be a finite number, got <type>` | `divide("5", 2)` |
| Non-finite argument (`NaN`, `Infinity`, `-Infinity`) | `TypeError` | `<operation>: <argument> must be a finite number, got <value>` | `average([1, float("nan")])` |

Strings are rejected, not converted: `discount(100, "10")` raises
`TypeError: discount: percent must be a finite number, got str`.

Valid input (finite `int` or `float`, including negative, decimal, `-0.0`,
`sys.float_info.max` and the smallest positive float) returns normal results,
for example `divide(7, 2) == 3.5`.
