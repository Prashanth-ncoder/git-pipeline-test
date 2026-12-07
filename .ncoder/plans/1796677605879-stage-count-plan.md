# Plan: add stage_count(path) to qa_pipeline/record.py

## Goal
Add `stage_count(path)` returning the number of saved stage records at `path`.

## Decisions
- Implement as `return len(_read_records(Path(path)))`, reusing the existing reader.
- Behaviour follows `load_records`: a missing or blank file gives 0; invalid JSON or non-list JSON raises `ValueError`.
- No new dependencies and no export changes (`qa_pipeline/__init__.py` is unchanged).

## Steps
1. Add `stage_count(path)` after `load_records` in `qa_pipeline/record.py`, with a docstring in the same style as the others.
2. Add `tests/test_record_count.py` (or extend `tests/test_record.py`) covering:
   - no file gives 0
   - a blank file gives 0
   - the count after 1 and after 3 `record_stage` calls
   - an invalid file raises `ValueError`
3. Run `python -m pytest -q tests`. Bare `pytest` fails at collection in this repo.

## Risks
- Reads the whole file, so cost is linear in record count (acceptable at this size).
- Same unlocked read behaviour as `load_records`.
