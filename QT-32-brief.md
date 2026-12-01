# Story brief: QT-32 Explain calc.py and list its functions (no code changes)

## Goal

The QA team gets a plain-English list of the functions in `calc.py`, each with a one-line description, its input and output types, and the known empty-list failure of `average()`, so testers know what to cover. No code changes.

## Found in Jira

* **QT-32** (this story): Task, To Do, unassigned, no parent, no sub-tasks, no issue links, no remote links, no labels, no components. Comments: the read tool did not return any; to be confirmed.
* **QT-13** "Explain what calc.py does, and list its functions." (Task, To Do): the same request in other words. Its brief covers `average()` and `discount()` and their returns. Overlap: QT-32 repeats QT-13; this brief follows the same behaviour.
* **QT-16** (sub-task of QT-13): "Explain average() and discount() in calc.py and what each returns". Overlaps on the function list.
* **QT-15** (sub-task of QT-13): lists `test_calc.py` and confirms no files change. Overlaps on the no-change rule.
* **QT-17** (sub-task of QT-13): flags that `average([])` raises `ZeroDivisionError`. Overlaps on `average()`.
* **QT-14** "Make average([]) return 0 instead of raising ZeroDivisionError" (Task, To Do). Conflict in intent: QT-13, QT-16 and QT-17 describe the current raise; QT-14 proposes changing it. QT-32 describes current behaviour only.
* **QT-18** (sub-task of QT-14): the guard in `calc.py`. Not linked to QT-32; a change to `calc.py` would belong there.
* **QT-19** (sub-task of QT-14): tests for `average([])`. No overlap with QT-32's no-change rule.

## Found in Confluence

None found. CQL search for `calc.py`, `QT-32` and `git-pipeline-test` returned one page, "Release Notes | devnext-aws | 2026-12-01" (id 14811161), which does not describe the feature. No Confluence space is named in this run, so no page is written.

## Found in code

Code read from the repository `Prashanth-ncoder/git-pipeline-test` (the `genisis-technology-solutions/git-pipeline-test` lookups returned 404).

* `calc.py` is not on `main` (commit 03f742b, which holds only `README.md`), not on the QT-13 branch, and not on the story branch. `story/QT-32-explain-calc-py-and-list-its-functions-n` does not exist on GitHub yet.
* `calc.py` is on `qa/nonsf-review-1` (blob a138d52, 296 bytes):

```python
def average(values):
    """Return the mean of a list of numbers."""
    return sum(values) / len(values)

def discount(price, percent):
    """Return the price after a percent discount."""
    return price - price * percent / 100
```

Behaviour derived by reading the code, not by running it:

* `average([2, 4])` returns `3.0`. `average([5])` returns `5.0`. `average([])` raises `ZeroDivisionError`.
* `discount(100, 10)` returns `90.0`. `discount(100, 150)` returns `-50.0`. `discount(100, -10)` returns `110.0`. No range check.

The local workspace holds only `README.md`. `test_calc.py` and `test_app.py` exist on `qa/nonsf-review-1` and were not read for this brief.

## Acceptance criteria

1. Given `calc.py` on the story branch, when the brief is read, then it lists each function (`average`, `discount`) with a one-line description.
2. Given `average(values)`, when a reader looks up its types, then the input is a list of numbers (int or float) and the output is a float (the arithmetic mean).
3. Given `discount(price, percent)`, when a reader looks up its types, then both inputs are numbers and the output is a float (`price - price * percent / 100`).
4. Negative: given `average([])`, when the brief describes it, then it states the call raises `ZeroDivisionError` and returns no value.
5. Boundary: given `average([5])`, when the brief describes it, then it states the result is `5.0`.
6. Boundary: given `discount(100, 150)` and `discount(100, -10)`, when the brief describes them, then it states no range check is made and gives `-50.0` and `110.0`.
7. Given the story is complete, when the `git-pipeline-test` repository is checked, then no file is edited, committed or pushed.

## Assumptions

* `calc.py` on `qa/nonsf-review-1` is the source for this brief, because it is the only copy. The story branch must be created from `main` at develop time, and `main` does not have `calc.py`; develop must resolve that first.
* The repository is read as `Prashanth-ncoder/git-pipeline-test`, because the `genisis-technology-solutions` path returns 404.
* Types are stated from the code (Python is dynamically typed). They are not confirmed by running the code.
* No Jira comment is posted with the brief; the description carries it. Acceptance criterion 4 of the ticket is met by this description and by the nCoder output.
* The comments on QT-32 could not be read with the available tools. None are assumed.

## Open questions

* Does QT-32 replace QT-13 (same request)? Suggested answer: yes; keep QT-13's sub-tasks as the record of the earlier analysis and close QT-32 against this brief.
* Should `calc.py` live on `main`? Suggested answer: yes, once the owner confirms; develop should not start on a branch without it.
* Should `average([])` keep raising? Suggested answer: decided under QT-14, not here; this brief describes current behaviour.

## Out of scope

* Any change to `calc.py`, `test_calc.py`, `test_app.py` or `README.md` (the fix is QT-18; tests are QT-19).
* Describing functions other than `average()` and `discount()`.
* Running or writing tests.
* Confluence pages (no space named).

## Original request

Summary: Explain calc.py and list its functions (no code changes)

Description: The QA team needs a plain-English list of what `calc.py` does, so testers know what to cover. No code should change.

Acceptance criteria
1. The story output lists each function in `calc.py` with a one-line description of what it does.
2. The output includes the input and output types for each function.
3. No file in `git-pipeline-test` is edited, committed, or pushed.
4. The story result is posted as a comment on the Jira issue, or shown in nCoder if no comment is possible.

## nCoder links

* Jira story: QT-32 (this issue).
* Related: QT-13 (same request), QT-14 (conflict in intent).
* Story branch: story/QT-32-explain-calc-py-and-list-its-functions-n (not on GitHub yet).
* Pull request base: main.
* Confluence page: none (no space named in this run).

---

Generated with nCoder (AI). Review before use.
