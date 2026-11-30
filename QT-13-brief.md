# Story brief: QT-13 Explain what calc.py does, and list its functions

Status: saved in nCoder. Not yet written to the QT-13 Jira description (`jira:pending`): editJiraIssue rejected the `fields` argument on every attempt in this run. No Confluence page written: no space named (`confluence:pending`).

## Goal

A reader of the repository gets a plain-language explanation of `calc.py`: its two functions, `average(values)` and `discount(price, percent)`, what each returns, and the known failure of `average([])`. No code changes.

## Found in Jira

* **QT-13** (this story): Task, To Do, no parent epic, no labels, no components, unassigned. Comments: not retrieved in this run (to be confirmed).
* **Sub-tasks:** QT-15 (list `test_calc.py`, no files change), QT-16 (explain `average()` and `discount()` and their returns), QT-17 (flag that `average([])` raises `ZeroDivisionError`). Each overlaps this brief.
* **QT-14** "Make average([]) return 0 instead of raising ZeroDivisionError" (Task, To Do): conflict in intent. QT-13 and QT-17 flag the `ZeroDivisionError` and change nothing; QT-14 proposes changing it. QT-13 does not implement QT-14.
* **QT-11** "Add a hello note to README -QA" (Task) and sub-task QT-12: unrelated.

## Found in Confluence

None found. Searches for `QT-13`, `calc.py` and `calc` returned no results in an earlier run. No Confluence space is named in this run, so no Confluence page was written (`confluence:pending`).

## Found in code

`calc.py` and `test_calc.py` are not on `main` or the story branch. They were read from `Prashanth-ncoder/git-pipeline-test`, branch `qa/nonsf-review-1` (the only copy found):

```python
def average(values):
    return sum(values) / len(values)

def discount(price, percent):
    return price - price * percent / 100
```

Behaviour, checked by running the functions in the QA suite in an earlier run: `average([2,4])` = 3.0; `average([5])` = 5.0; `average([])` raises `ZeroDivisionError`; `average(['a'])` raises `TypeError`; `discount(100,10)` = 90.0; `discount` has no range check (`discount(100,150)` = -50.0, `discount(100,-10)` = 110.0).

`test_calc.py` on the same branch has two tests: `test_average` (`average([2,4]) == 3`) and `test_discount` (`discount(100,10) == 90`). It does not test `average([])`.

## Acceptance criteria

1. Given the story branch, when the analysis of `calc.py` is read, then it names both `average()` and `discount()`.
2. Given the analysis, when a reader looks up `average()`, then it states what `average()` returns for a non-empty list of numbers.
3. Given the analysis, when a reader looks up `discount()`, then it states what `discount()` returns for its inputs.
4. Negative case: given `average([])`, when the analysis describes it, then it states that the call raises `ZeroDivisionError` and does not return a value.
5. Boundary: the analysis states the one-element list case of `average()` (`average([5])` returns `5.0`).
6. Given the analysis, when a reader looks for tests, then it lists `test_calc.py` as the test file.
7. Given the story is complete, when the repository diff is checked, then no code files have changed.

## Assumptions

* The analysis is delivered as documents in the story; repository code is not changed.
* The `qa/nonsf-review-1` copy of `calc.py` is the analysis source, since it is the only copy.
* QT-14 is a separate decision and is not part of QT-13.
* No Confluence page is written: no space is named in this run.

## Open questions

* Does `discount()` take a whole-number percent, and should out-of-range percents be rejected? Suggested answer: the story owner decides; the current code does not reject them.
* Should `calc.py` be on `main` or the story branch? Suggested answer: the owner decides; this analysis relies on the QA branch copy.
* Should `average([])` raise or return 0? Suggested answer: decided under QT-14, not QT-13.

## Out of scope

* Changing `average()`, `discount()` or any other code, including the QT-14 behaviour change.
* Adding or editing tests in `test_calc.py`.
* Publishing to Confluence (no space named).
* Reviewing other files in the repository.

## Original request

1. The analysis names both functions, `average()` and `discount()`.
2. It says what each one returns.
3. It flags that `average([])` raises ZeroDivisionError.
4. It lists the test file, `test_calc.py`.
5. No files change.

## nCoder links

* Jira story: QT-13 (this issue).
* Sub-tasks: QT-16, QT-17, QT-15.
* Pull request: https://github.com/Prashanth-ncoder/git-pipeline-test/pull/11 (Prashanth-ncoder/git-pipeline-test#11).
* Storyboard: artifact ast_d05259a3506a9f194ea93f91cf0c850b (docs/ncoder/QT-13-storyboard.md).
* UAT plan sheet: artifact ast_305e6c83729c908c0397b035b03a4d26 (docs/ncoder/QT-13-uat-plan.xlsx).
* Design document: artifact ast_c8c614f05552fa0aeaded4c0aca73900 (docs/ncoder/QT-13-design.md).
* Story branch: story/QT-13-explain-what-calc-py-does-and-list-its-f.

---

Generated with nCoder (AI). Review before use.
