# QT-15 storyboard: list test_calc.py and confirm no files change

Story: As a reviewer of the repository, I want the analysis to list the test file for `calc.py`, and I want the repository left unchanged, so that the explanation is safe to read and does not alter the code.

Parent: QT-13. Points: 1.

## Frames

Criterion numbers in frames are local to this storyboard, not the QT-13 criteria (1 to 7).

1. **Reviewer**: opens the QT-15 analysis (`docs/ncoder/QT-15-test-calc-tests.md`). **Sees**: "tests in test_calc.py" with the test file named. Criterion 1.
2. **Reviewer**: reads the two tests. **Sees**: `test_average` (`average([2, 4]) == 3`) and `test_discount` (`discount(100, 10) == 90`), marked passes. Criterion 1.
3. **Negative**: reviewer looks for a claim about tests not run. **Sees**: no pass or fail claim beyond the recorded run. Criterion 2.
4. **Boundary**: reviewer looks for `average([])` in the tests. **Sees**: "Neither covers an empty list", stated as a gap. Criterion 3.
5. **Unreadable test file (fallback)**: if the file cannot be read, the analysis says "to be confirmed". Not triggered: the file was read from `origin/qa/nonsf-review-1`.
6. **Done**: reviewer checks the diff. **Sees**: only `docs/ncoder/` changed. Criterion 4.

## Not shown

* Editing or running tests (out of scope).

```mermaid
flowchart LR
  A["Reviewer: opens QT-15 analysis / sees test_calc.py listed"] --> B["Reviewer: reads two tests, both pass"]
  B --> C["Reviewer: checks no pass claim beyond recorded run"]
  C --> D["Reviewer: sees empty-list and out-of-range not covered"]
  D --> E["Reviewer: checks diff / sees only docs changed"]
  A -. unreadable file .-> F["Analysis says to be confirmed"]
```
