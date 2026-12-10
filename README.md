# git-pipeline-test
## Tests

Install pytest and run the tests from the repo root:

    pip install pytest
    pytest

## Usage

Record a stage and read the saved records back with `qa_pipeline`:

```python
from qa_pipeline import record_stage, load_records, count_records

record = record_stage("runs/records.json", "Develop", "coder", "python-tests", "haiku")
print(record)  # {'stage': 'Develop', 'agent': 'coder', 'skill': 'python-tests', 'model': 'haiku'}

for item in load_records("runs/records.json"):
    print(item["stage"], item["agent"], item["skill"], item["model"])

print(count_records("runs/records.json"))  # number of saved records, 0 if no file
```
