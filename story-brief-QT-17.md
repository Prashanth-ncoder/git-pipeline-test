# Story brief: QT-17 Flag that average([]) raises ZeroDivisionError in the calc.py analysis

## Goal

A reviewer of the repository reads in the QT-13 analysis that `average([])` in `calc.py` raises `ZeroDivisionError` and returns no value, and that no fallback exists, so the empty-list failure is known and not described as handled.

## Found in Jira

* **QT-17** (this story): Subtask of QT-13, To Do, unassigned, label `ai-generated`, no comments returned by the read.
* **QT-13** (parent): Task "Explain what calc.py does, and list its functions." Its brief is the source of truth for this sub-task; its sub-tasks are QT-15, QT-16, QT-17.
* **QT-16** (sibling): "Explain average() and discount() in calc.py and what each returns". Overlaps on `average()`; it also describes `average([])` as an empty-list failure, consistent with this story.
* **QT-15** (sibling): "List test_calc.py in the calc.py analysis and confirm no files change". No overlap.
* **QT-14** (Task, To Do): "Make average([]) return 0 instead of raising ZeroDivisionError". **Conflict in intent:** QT-14 changes the behaviour this story describes. QT-17 names QT-14 as a separate decision and does not block it; the analysis becomes stale if QT-14 merges.
* **QT-18** (Subtask of QT-14, To Do): "Return 0 for average([]) in calc.py". Same conflict as QT-14; this story does not implement it.
* **QT-11** "Add a hello note to README" and sub-task **QT-12**: unrelated.

## Found in Confluence

None found. CQL search for `QT-17`, `average`, `ZeroDivisionError` and `calc.py` returned no results. No Confluence space is chosen for this run, so no page was written.

## Found in code

* `calc.py` is not on the story's repository: `genisis-technology-solutions/git-pipeline-test` has no branch `story/QT-17-flag-that-average-raises-zerodivisionerr`, and the local workspace holds only `README.md`.
* The copy read is `Prashanth-ncoder/git-pipeline-test`, branch `qa/nonsf-review-1`, commit `2b8c65f`, file `calc.py` (the same copy QT-13 and QT-16 used):

```python
def average(values):
    """Return the mean of a list of numbers."""
    return sum(values) / len(values)
```

* Behaviour derived by reading the code, not executed: `average([])` computes `0 / 0` and raises `ZeroDivisionError`; there is no `try`, default value or guard in the function. `average([5])` returns `5.0`. `average([2, 4])` returns `3.0`.
* `test_calc.py` on the same commit asserts only `average([2, 4]) == 3` and `discount(100, 10) == 90`; it has no empty-list test.
* `code_graph` has no index for this repository yet; callers of `average` were not checked by graph.

## Acceptance criteria

1. Given the analysis, when the `average([])` entry is read, then it states that the call raises `ZeroDivisionError` and returns no value.
2. Negative: given the analysis, when a reader looks for a fallback value for `average([])`, then it states that none exists in the code (the code has no guard, default or `try`), with "to be confirmed" only if the code cannot be read.
3. Boundary: given the analysis, when the empty-list case is described, then it is named as a known failure and is not described as handled.
4. Given the analysis, when the one-element case `average([5])` is read, then it is not presented as the empty-list case (it returns `5.0`).
5. Given the story is complete, when the repository diff is checked, then no code or test file has changed.

## Assumptions

* The analysis is delivered as a document in the story; `calc.py` and `test_calc.py` are not changed.
* The `qa/nonsf-review-1` copy of `calc.py` is the source, as in QT-13 and QT-16, because the story's repository does not hold it.
* Behaviour is stated from reading the code, not from running it.
* QT-14 and QT-18 (behaviour change to 0) are not part of this story; the analysis describes current behaviour only.

## Open questions

* Should the analysis be updated when QT-14 or QT-18 merges? Suggested answer: yes, in a follow-up story after the QT-14 decision.
* Which branch should hold `calc.py`? Suggested answer: the owner decides; this analysis relies on the QA-branch copy.

## Out of scope

* Making `average([])` return 0 or any other value (QT-14, QT-18).
* Adding or editing tests in `test_calc.py`.
* Changing `average()`, `discount()` or any other code.
* Publishing to Confluence (no space chosen for this run).

## Original request

Summary: Flag that average([]) raises ZeroDivisionError in the calc.py analysis

**Story:** As a reviewer of the repository, I want the analysis to flag that `average([])` raises `ZeroDivisionError`, so that callers know the empty-list case fails.

**Acceptance criteria**

* Given the analysis, when the `average([])` entry is read, then it states that the call raises `ZeroDivisionError` and returns no value.
* Negative: given the analysis, when a reader looks for a fallback value for `average([])`, then the analysis states that none exists in the code (or that it is "to be confirmed").
* Boundary: given the analysis, when the empty-list case is described, then it is named as a known failure and is not described as handled.

**Out of scope**

* Making `average([])` return 0 or any other value (QT-14 proposes this; it is a separate decision).
* Adding or editing tests.

**Parent:** QT-13. Points: 1. Source of truth: the QT-13 story brief.

## nCoder links

* Jira story: QT-17 (this issue). Parent: QT-13 (https://ncoder.atlassian.net/browse/QT-13).
* Related: QT-14 and QT-18 (conflicting behaviour change), QT-16 (same function), QT-15.
* Story branch: story/QT-17-flag-that-average-raises-zerodivisionerr (not found on `genisis-technology-solutions/git-pipeline-test`).
* Pull request base: main.
* Confluence: no page written (no space chosen).
* Jira write: `jira:pending` (editJiraIssue rejected the `fields` argument on every attempt).
