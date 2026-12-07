# QT-100 story brief

## Goal
QA dashboard users get a quick summary of a saved stage-record file via `summarize_stages(path)`.

## Found in Jira
QT-100 only; no parent, links or comments.

## Found in Confluence
None: no space is linked.

## Found in code
`qa_pipeline/record.py` provides `record_stage` and `load_records(path)` (returns `[]` for a missing file).

## Acceptance criteria
- AC-1: 3 records (elaborate, develop, develop) give total 3 and by_stage {"elaborate": 1, "develop": 2}.
- AC-2: models lists each model once, sorted.
- AC-3: a missing file returns total 0, empty by_stage, empty models, no exception.
- AC-4: a record with model None counts in total and by_stage, not in models.
- AC-5: all tests pass, existing included.
- AC-6: no existing file is changed.

## Assumptions
- A record missing the `model` key is treated like None.

## Open questions
None.

## Out of scope
CLI, output formatting, changes to `record_stage`.
