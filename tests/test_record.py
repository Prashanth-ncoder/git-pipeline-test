import json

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


def test_load_returns_empty_list_when_no_file(tmp_path):
    assert load_records(tmp_path / "missing.json") == []


def test_count_returns_zero_and_creates_no_file_when_missing(tmp_path):
    path = tmp_path / "missing.json"
    assert count_records(path) == 0
    assert not path.exists()


def test_count_matches_saved_records(tmp_path):
    path = tmp_path / "records.json"
    record_stage(path, "Design", "architect", "design", "sonnet")
    record_stage(path, "Test", "tester", "pytest", "haiku")
    assert count_records(path) == 2
    assert count_records(path) == len(load_records(path))


def test_count_returns_zero_for_empty_list(tmp_path):
    path = tmp_path / "records.json"
    path.write_text("[]")
    assert count_records(path) == 0


def test_count_handles_volume(tmp_path):
    path = tmp_path / "records.json"
    path.write_text(json.dumps([{"stage": f"s{i}"} for i in range(1000)]))
    assert count_records(path) == 1000


def test_count_raises_on_invalid_json_and_leaves_file_unchanged(tmp_path):
    path = tmp_path / "records.json"
    path.write_text("not json")
    with pytest.raises(json.JSONDecodeError):
        count_records(path)
    assert path.read_text() == "not json"


def test_count_raises_same_error_as_load_records(tmp_path):
    path = tmp_path / "records.json"
    path.write_text("not json")
    with pytest.raises(json.JSONDecodeError) as load_error:
        load_records(path)
    with pytest.raises(type(load_error.value)):
        count_records(path)


def test_count_records_is_exported_from_package():
    import qa_pipeline

    assert "count_records" in qa_pipeline.__all__
    assert qa_pipeline.count_records is count_records
