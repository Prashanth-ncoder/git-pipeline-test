# QT-17: Flag that average([]) raises ZeroDivisionError in the calc.py analysis

Parent: QT-13. Points: 1. Single story; no dependency. Related, not blocking: QT-14 and QT-18 (propose `average([])` returns 0; separate decision).

**Story:** As a reviewer of the repository, I want the QT-13 analysis of `calc.py` to flag that `average([])` raises `ZeroDivisionError`, so that callers know the empty-list case fails.

**Acceptance criteria**

- Given the `calc.py` analysis (`docs/ncoder/QT-17-analysis.md`), when the `average([])` entry is read, then it states that the call raises `ZeroDivisionError` and returns no value.
- Negative: given the analysis, when a reader looks for a fallback value for `average([])`, then it states that none exists in the code (no guard, default or `try` in `average()`), or "to be confirmed" if the code cannot be read.
- Boundary: given the analysis, when the empty-list case is described, then it is named a known failure and is not described as handled; `average([5])` is shown as `5.0`, not as the empty-list case.
- Given the story is complete, when the repository diff against `main` is checked, then no code or test file has changed.

**Out of scope**

- Making `average([])` return 0 or any other value (QT-14, QT-18).
- Adding or editing tests in `test_calc.py`.
- Changing `average()`, `discount()` or any other code.
- Publishing to Confluence (no space chosen for this run).
