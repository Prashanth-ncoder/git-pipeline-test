## Story brief

## Goal
Callers get `is_valid_email`, `is_valid_phone` and `validate_user` in `utils/validators.py`, standard library only, so user input can be checked without exceptions.

## Found in Jira
QT-99 only; no parent, sub-tasks, links or comments supplied.

## Found in Confluence
None found; no Confluence space is linked.

## Found in code
`qa_pipeline/record.py` and `tests/test_record.py` exist; no `utils/` package. Existing files must not change.

## Acceptance criteria
- AC-1 Valid email: `is_valid_email` is True.
- AC-2 Email with no "@": False.
- AC-3 "" or None: False, no exception.
- AC-4 Valid Indian mobile: `is_valid_phone` is True.
- AC-5 "1234567890": False.
- AC-6 `validate_user` with bad email and phone: valid False, 2 errors.
- AC-7 All tests in `tests/test_validators.py` pass.
- AC-8 No existing file is changed.

## Assumptions
- No `utils/__init__.py` (namespace package); the test adds the repo root to `sys.path`.
- Domain needs a "." with text on both sides of each dot.
- "+91" or "0" prefix is stripped after removing spaces and hyphens.
- Non-dict input to `validate_user` gives both errors.

## Open questions
None blocking.

## Out of scope
Full RFC 5322 parsing, other countries' phone formats, changes to existing files.
