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

Record a stage, then read back all saved records:

```python
from qa_pipeline.record import load_records, record_stage

record_stage("runs/records.json", "qa", agent="qa", skill="stack-validate", model="example-model")
print(load_records("runs/records.json"))
```
