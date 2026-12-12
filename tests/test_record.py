import pytest

from qa_pipeline import record_stage, load_records, count_records


def test_record_stage_saves_all_fields(tmp_path):
    path = tmp_path / "records.json"
    record = record_stage(path, "Develop", "coder", "python-tests", "haiku")
    assert record == {"stage": "Develop", "agent": "coder", "skill": "python-tests", "model": "haiku"}
    assert load_records(path) == [record]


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


@pytest.mark.parametrize("stage", [123, 4.5, ["x"]])
def test_non_string_stage_raises_value_error(tmp_path, stage):
    with pytest.raises(ValueError, match="must be a string"):
        record_stage(tmp_path / "records.json", stage, "a", "s", "m")


def test_load_returns_empty_list_when_no_file(tmp_path):
    assert load_records(tmp_path / "missing.json") == []


def test_rejected_empty_stage_writes_nothing(tmp_path):
    path = tmp_path / "records.json"
    with pytest.raises(ValueError):
        record_stage(path, "", "a", "s", "m")
    assert not path.exists()


def test_load_returns_records_from_existing_file(tmp_path):
    path = tmp_path / "records.json"
    path.write_text('[{"stage": "Plan", "agent": "a", "skill": "s", "model": "m"}]')
    assert load_records(str(path)) == [{"stage": "Plan", "agent": "a", "skill": "s", "model": "m"}]


def test_count_records_returns_saved_count(tmp_path):
    path = tmp_path / "records.json"
    record_stage(path, "Design", "architect", "design", "sonnet")
    record_stage(path, "Test", "tester", "pytest", "haiku")
    assert count_records(path) == 2


def test_count_records_is_zero_when_no_file(tmp_path):
    assert count_records(tmp_path / "missing.json") == 0
