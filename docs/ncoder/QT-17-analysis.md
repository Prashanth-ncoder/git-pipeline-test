# QT-17: calc.py analysis entry for average([])

Source: `calc.py` on `qa/nonsf-review-1` (last changed in commit `fa652a1`). Read from code, not executed.

## average(values)

- Code: `return sum(values) / len(values)`
- `average([5])` returns `5.0`.
- `average([])` raises `ZeroDivisionError` (failure, not handled). It returns no value.
- Fallback: none. There is no guard, default or `try` in `average()`.

## Known failure

The empty-list case `average([])` is a known failure: `ZeroDivisionError` is raised. Callers must not pass an empty list unless they catch that error themselves. Changing this behaviour is out of scope here (QT-14, QT-18).
