# QT-27 storyboards

Persona for all stories: Maintainer of the calc helpers (the developer who owns `calc.py`, its tests and its README). Terms follow the Python code: `ZeroDivisionError`, `TypeError`, `OverflowError`, `float("nan")`, `float("inf")`, `sys.float_info.max`, and the smallest positive subnormal `5e-324`.

## QT-30 (QT-27-A): Record valid-input baseline

Frames:
1. Maintainer: runs the baseline test on the current commit. Sees: a recorded result for negative, decimal, `sys.float_info.max` and `5e-324` for each helper. Next: values are stored before any change. (AC 1)
2. Maintainer: runs the baseline with a valid non-zero divisor. Sees: the result equals the recorded value. (AC 2)
3. Maintainer: runs the baseline with a non-finite or non-numeric input. Sees: no value is recorded for it. (AC 3, negative)
4. Maintainer: re-runs the suite after the change. Sees: every valid-input result equals its recorded value. (AC 4)

```mermaid
flowchart LR
  A["Maintainer: runs baseline / sees recorded values for valid inputs"] --> B["Maintainer: runs with valid divisor / sees result equal to baseline"]
  B --> C["Maintainer: runs with non-finite input / sees no baseline recorded"]
  C --> D["Maintainer: re-runs after change / sees every valid result unchanged"]
```

Not shown: none.

## QT-31 (QT-27-B): Division-by-zero tests

Frames:
1. Maintainer: runs `divide(5, 0)`. Sees: `ZeroDivisionError` with message `divide: division by zero`. (AC 1)
2. Maintainer: runs `divide(0, 0)`, then `divide(5, -0.0)`. Sees: the same `ZeroDivisionError`. (AC 2)
3. Maintainer: runs `divide(5, 2)`. Sees: no error, result equals baseline. (AC 3, negative)
4. Maintainer: runs `divide(5, sys.float_info.max)`. Sees: a finite result, no error. (AC 4, boundary)
5. Maintainer: runs `divide(1, 5e-324)`. Sees: `OverflowError` naming `divide`. (AC 4, boundary)

```mermaid
flowchart LR
  A["Maintainer: divide(5, 0) / sees ZeroDivisionError naming the operation"] --> B["Maintainer: 0/0 and -0.0 / sees the same ZeroDivisionError"]
  B --> C["Maintainer: non-zero divisor / sees no error, baseline result"]
  C --> D["Maintainer: divisor sys.float_info.max / sees a finite result"]
```

Not shown: none.

## QT-28 (QT-27-C): Non-numeric and non-finite input tests

Frames:
1. Maintainer: runs `divide("5", 2)`. Sees: `TypeError` naming the operation and the argument; no value returned. (AC 1)
2. Maintainer: runs with `float("nan")`, `float("inf")`, `float("-inf")`. Sees: `TypeError` naming the operation and the argument. (AC 2)
3. Maintainer: runs with `None`, `True`, a list or a dict. Sees: `TypeError` naming the operation and the argument. (AC 3, negative)
4. Maintainer: runs with `sys.float_info.max` and `5e-324`. Sees: accepted, result equals baseline. (AC 4, boundary)
5. Maintainer: runs with `10**400`. Sees: `OverflowError` naming the operation. (AC 4, boundary)

```mermaid
flowchart LR
  A["Maintainer: string \"5\" / sees TypeError, no value"] --> B["Maintainer: nan, inf, -inf / sees TypeError"]
  B --> C["Maintainer: None, True, list, dict / sees TypeError"]
  C --> D["Maintainer: float max, 5e-324 / sees accepted result"]
```

Not shown: none.

## QT-29 (QT-27-D): README error section

Frames:
1. Maintainer: opens the README error section. Sees: each error case from QT-25 and QT-26 listed. (AC 1)
2. Maintainer: reads one case. Sees: its error type, message format and one example. (AC 2)
3. Maintainer: looks for the error section with it removed (negative). Sees: the section is missing and the README does not document the behaviour. (AC 3)
4. Maintainer: reads a valid-input example. Sees: a returned value, not an error. (AC 4, boundary)

```mermaid
flowchart LR
  A["Maintainer: opens README error section / sees every error case"] --> B["Maintainer: reads a case / sees type, format, example"]
  B --> C["Maintainer: section removed / sees the gap in the docs"]
  B --> D["Maintainer: reads a valid example / sees a returned value"]
```

Not shown: none.

## Dependencies
QT-30 first (baseline values), then QT-31 and QT-28 (error tests use the baseline), then QT-29 (README documents the tested behaviour).
