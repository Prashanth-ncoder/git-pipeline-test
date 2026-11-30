# Storyboard: QT-17 Flag that average([]) raises ZeroDivisionError

Parent: QT-13 (analysis of `calc.py`). Points: 1. Single story, no dependency.

Role: reviewer of the repository (reads the analysis; no code change).

## Storyboard

```mermaid
flowchart LR
  F1["Reviewer: opens the QT-13 analysis / sees the calc.py entries for average() and discount()"] --> F2["Reviewer: reads the average([]) entry / sees that it states ZeroDivisionError and no return value"]
  F2 --> F3["Reviewer: looks for a fallback value for average([]) / sees that none exists in the code, or 'to be confirmed'"]
  F3 --> F4["Reviewer: reads the empty-list case / sees it named a known failure, not handled"]
  F4 --> F5["Reviewer: reads average([5]) / sees 5.0, not presented as the empty-list case"]
  F5 --> F6["Reviewer: checks the repository diff / sees no code or test file changed"]
  F2 -. "unhappy: code cannot be read" .-> F7["Reviewer: sees 'to be confirmed' and why"]
```

## Frames

| # | Who | Does | Sees | Next | Criterion |
|---|-----|------|------|------|-----------|
| 1 | Reviewer | Opens the QT-13 analysis | The entries for `average()` and `discount()` | Reads the `average([])` entry | Not shown (context frame) |
| 2 | Reviewer | Reads the `average([])` entry | States that the call raises `ZeroDivisionError` and returns no value | Looks for a fallback | AC1 |
| 3 | Reviewer | Looks for a fallback value | States that none exists in the code, or "to be confirmed" | Reads the empty-list case | AC2 (negative) |
| 4 | Reviewer | Reads the empty-list case | Named a known failure, not handled | Checks the one-element case | AC3 (boundary) |
| 5 | Reviewer | Reads the `average([5])` entry | Shows `5.0`, not the empty-list case | Checks the repository diff | AC4 |
| 6 | Reviewer | Checks the repository diff against `main` | No code or test file changed | Story complete | AC5 |
| 7 | Reviewer | Unhappy path: code cannot be read | "To be confirmed" with the reason | Story stays open for the owner | AC2 (alternative wording) |

Not shown: none.
