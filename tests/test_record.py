import pytest

from qa_pipeline import record_stage, load_records


def test_record_stage_saves_all_fields(tmp_path):
    path = tmp_path / "records.json"
    record = record_stage(path, "Develop", "coder", "python-tests", "haiku")
    assert record == {"stage": "Develop", "agent": "coder", "skill": "python-tests", "model": "haiku"}
    assert load_records(path) == [record]


def test_record_stage_stores_stripped_stage(tmp_path):
    path = tmp_path / "records.json"
    record = record_stage(path, "  Develop  ", "coder", "python-tests", "haiku")
    assert record["stage"] == "Develop"
    assert load_records(path)[0]["stage"] == "Develop"


def test_thousand_records_keep_call_order(tmp_path):
    path = tmp_path / "records.json"
    for i in range(1000):
        record_stage(path, f"Stage {i}", "coder", "python-tests", "haiku")
    stages = [r["stage"] for r in load_records(path)]
    assert len(stages) == 1000
    assert stages == [f"Stage {i}" for i in range(1000)]


def test_records_are_appended_in_order(tmp_path):
    path = tmp_path / "records.json"
    record_stage(path, "Design", "architect", "design", "sonnet")
    record_stage(path, "Test", "tester", "pytest", "haiku")
    stages = [r["stage"] for r in load_records(path)]
    assert stages == ["Design", "Test"]


@pytest.mark.parametrize("stage", ["", "   "])
def test_empty_stage_is_rejected(tmp_path, stage):
    with pytest.raises(ValueError):
        record_stage(tmp_path / "records.json", stage, "a", "s", "m")


def test_load_returns_empty_list_when_no_file(tmp_path):
    assert load_records(tmp_path / "missing.json") == []
