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

Record a stage and read the saved records back with `qa_pipeline`:

```python
from qa_pipeline import record_stage, load_records

record = record_stage("runs/records.json", "Develop", "coder", "python-tests", "haiku")
print(record)  # {'stage': 'Develop', 'agent': 'coder', 'skill': 'python-tests', 'model': 'haiku'}

for item in load_records("runs/records.json"):
    print(item["stage"], item["agent"], item["skill"], item["model"])
```

Running tests: `cd /workspace/git-pipeline-test && python3 -m pytest -q tests`
