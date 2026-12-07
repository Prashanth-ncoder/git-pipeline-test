import pytest

from qa_pipeline import load_records, record_stage, stage_order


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


def test_load_returns_empty_list_when_no_file(tmp_path):
    assert load_records(tmp_path / "missing.json") == []


def test_stage_order_returns_first_run_order_without_repeats(tmp_path):
    path = tmp_path / "records.json"
    for stage in ["Elaborate", "Test", "Elaborate", "Develop"]:
        record_stage(path, stage, "a", "s", "m")
    assert stage_order(path) == ["Elaborate", "Test", "Develop"]


def test_stage_order_missing_file_returns_empty_list(tmp_path):
    assert stage_order(tmp_path / "missing.json") == []


def test_stage_order_empty_records_returns_empty_list(tmp_path):
    path = tmp_path / "records.json"
    path.write_text("[]")
    assert stage_order(path) == []


def test_stage_order_many_repeats(tmp_path):
    path = tmp_path / "records.json"
    for i in range(300):
        record_stage(path, ["B", "A", "C"][i % 3], "a", "s", "m")
    assert stage_order(path) == ["B", "A", "C"]


def test_stage_order_is_case_sensitive(tmp_path):
    path = tmp_path / "records.json"
    for stage in ["test", "Test"]:
        record_stage(path, stage, "a", "s", "m")
    assert stage_order(path) == ["test", "Test"]
