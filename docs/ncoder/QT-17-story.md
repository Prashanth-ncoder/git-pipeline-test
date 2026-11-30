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

## nCoder links

- Pull request: https://github.com/Prashanth-ncoder/git-pipeline-test/pull/14 (not merged)
- Branch: `story/QT-17-flag-that-average-raises-zerodivisionerr`
- Analysis: `docs/ncoder/QT-17-analysis.md`; storyboard: `docs/ncoder/QT-17-storyboard.md`; UAT plan: `docs/ncoder/QT-17-uat-plan.xlsx`
- Design document: artifact `ast_6e447e4ca3f5525df50f3d84bf01b161` (Confluence page pending: `confluence:pending`)
- Jira story text: pending (`jira:pending`); design link: `jira-link:pending`

## Closing summary

- **Pull requests:** PR #14 (story branch into `main`), not merged; no CI checks reported.
- **Branch:** `story/QT-17-flag-that-average-raises-zerodivisionerr`; commits `03f742b`, `398b3d2`, `810e2bd`, `84b97d2`.
- **What was built:** the `average([])` entry in `docs/ncoder/QT-17-analysis.md` (ZeroDivisionError, no fallback, `average([5])` is `5.0`), the story, storyboard and UAT plan. No code or test file changed in the repo.
- **Tests:** 12 pytest cases (pytest 8.3.4, Python 3.13.5) against `calc.py` from `origin/qa/nonsf-review-1`: 12 passed, 0 failed. Negative and volume cases included. The tests are untracked in `.qa-run/`, not committed.
- **Validation:** skipped; the repository has no Salesforce or build validation target.
- **Manual steps:** decide whether to keep the storyboard in the repo; confirm that `average()` callers are unaffected; run the PR's checks once the repo has a CI workflow.
- **Open items:** Jira story text and design link pending; Confluence page pending (no space chosen); QT-14 and QT-18 decide whether `average([])` returns 0.
