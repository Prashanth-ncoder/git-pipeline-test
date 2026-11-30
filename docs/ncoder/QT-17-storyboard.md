# QT-17 storyboard: flag average([]) raises ZeroDivisionError

Story: As a reviewer of the repository, I want the analysis to flag that `average([])` raises `ZeroDivisionError`, so that callers know the empty-list case fails.

Parent: QT-13. Points: 1.

## Frames

Criterion numbers in frames are local to this storyboard, not the QT-13 criteria (1 to 7).

1. **Reviewer**: opens the QT-17 analysis (`docs/ncoder/QT-17-average-empty-list.md`). **Sees**: the entry "average([]) raises ZeroDivisionError". Criterion 1.
2. **Reviewer**: reads the cause. **Sees**: `average([])` computes `sum([]) / len([])`, which is `0 / 0`. Criterion 1.
3. **Negative**: reviewer looks for a fallback value. **Sees**: "The function does not return a value and does not handle the empty case". Criterion 2.
4. **Boundary**: reviewer checks whether the failure is handled. **Sees**: it is named as a known failure, not as handled. Criterion 3.
5. **Out of scope**: reviewer looks for the fix. **Sees**: QT-14 proposes returning 0; this analysis does not implement it.
6. **Done**: reviewer checks the diff. **Sees**: only `docs/ncoder/` changed. QT-13 criterion 7.

## Not shown

* Criterion 2 (no fallback value) is shown in frame 3 and is marked to be confirmed in the code if the QT-14 change lands.

```mermaid
flowchart LR
  A["Reviewer: opens QT-17 analysis / sees average([]) raises ZeroDivisionError"] --> B["Reviewer: reads sum([])/len([]) = 0/0"]
  B --> C["Reviewer: looks for fallback / sees none, no value returned"]
  C --> D["Reviewer: checks it is a known failure, not handled"]
  D --> E["Reviewer: checks QT-14 / sees fix not implemented here"]
```
