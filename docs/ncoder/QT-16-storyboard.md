# QT-16 storyboard: explain average() and discount()

Story: As a reviewer of the repository, I want a plain-language explanation of `average()` and `discount()` in `calc.py`, so that I can see what each returns without reading the code.

Parent: QT-13. Points: 1.

## Frames

Criterion numbers in frames are local to this storyboard, not the QT-13 criteria (1 to 7).

1. **Reviewer**: opens the QT-16 analysis (`docs/ncoder/QT-16-calc-functions.md`). **Sees**: the heading "average(values)" and the line "Returns the arithmetic mean". Criterion 1 and 2.
2. **Reviewer**: reads the example `average([2, 4])` returns `3.0`. **Sees**: the worked result. Criterion 2.
3. **Reviewer**: opens the `discount(price, percent)` section. **Sees**: "Returns price - price * percent / 100" and `discount(100, 10)` returns `90.0`. Criterion 3.
4. **Negative**: reviewer looks for the out-of-range percent. **Sees**: `discount(100, 150)` returns `-50.0` and `discount(100, -10)` returns `110.0`, with "no range check is applied". Criterion 3 (negative case).
5. **Boundary**: reviewer looks at a one-element list. **Sees**: `average([5])` returns `5.0`. QT-13 criterion 5 (boundary; now stated in the QT-16 analysis).
6. **Unhappy path**: reviewer looks at `average(['a'])`. **Sees**: a `TypeError`, marked out of scope for QT-13.
7. **Done**: reviewer checks the diff. **Sees**: only `docs/ncoder/` changed, no code file. Criterion 7.

## Not shown

* Criterion 4 (empty-list failure) belongs to QT-17.
* Criterion 6 (test file listing) belongs to QT-15.

```mermaid
flowchart LR
  A["Reviewer: opens QT-16 analysis / sees average(values) mean"] --> B["Reviewer: reads average([2,4]) = 3.0"]
  B --> C["Reviewer: opens discount / sees price - price*percent/100"]
  C --> D["Reviewer: reads discount(100,10) = 90.0"]
  D --> E["Reviewer: checks out-of-range percent / sees -50.0 and 110.0, no check"]
  E --> F["Reviewer: checks diff / sees only docs changed"]
  D -. unhappy path .-> G["Reviewer: average(['a']) / sees TypeError, out of scope"]
```
