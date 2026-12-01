# p1-tracker

Small library that records client P1 bugs and renders them as a Markdown report.

## Requirements

- Python 3.10 or newer

## Install and test

```bash
python -m venv .venv
. .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[test]"
pytest
```

## Usage

```python
from p1_tracker import Bug, Status, render_markdown

bugs = [Bug("SEDE-801", "Stage shown done with no checks", Status.FAIL, area="Pipeline")]
print(render_markdown(bugs))
```

## Rules

- `bug_id` must look like `SEDE-123`, optionally followed by a short suffix in brackets.
- `title` must not be blank.
- `status` must be a `Status` value.

Invalid records raise `ValidationError` and never reach a report.
