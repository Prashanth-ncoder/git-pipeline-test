# git-pipeline-test
## Tests

Install pytest and run the tests from the repo root:

    pip install pytest
    pytest

## Running tests

From the repo root, run `pytest` (testpaths is set to `tests`). Use `pytest -q tests/test_record.py` to run a single file.

## Contributing

Create a branch, make your change with tests, run `python -m pytest -q tests`, and open a pull request against `main`.

## Usage

Record a stage with `record_stage` and read the saved list back with `load_records`:

```python
from qa_pipeline.record import load_records, record_stage

path = "runs/stages.json"
record_stage(path, "build", agent="ncoder", skill="stack-validate", model="example-model")
for rec in load_records(path):
    print(rec["stage"], rec["agent"], rec["skill"], rec["model"])
```
