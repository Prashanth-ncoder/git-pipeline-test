import pytest

from qa_pipeline import record_stage

# Rows from stages.csv: (stage, agent, skill, model, should_fail)
ROWS = [
    ("Design", "architect", "design", "sonnet", "no"),
    ("Develop", "coder", "python-tests", "haiku", "no"),
    ("  ", "tester", "pytest", "haiku", "yes"),
    ("Review", "reviewer", "code-review", "opus", "no"),
]


@pytest.mark.parametrize("stage, agent, skill, model, should_fail", ROWS)
def test_record_stage_for_csv_row(tmp_path, stage, agent, skill, model, should_fail):
    path = tmp_path / "records.json"
    if should_fail == "yes":
        with pytest.raises(ValueError):
            record_stage(path, stage, agent, skill, model)
    else:
        record = record_stage(path, stage, agent, skill, model)
        assert record == {"stage": stage.strip(), "agent": agent, "skill": skill, "model": model}
