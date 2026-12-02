import json

import pytest

from qa_pipeline import record_stage, load_records


def test_record_stage_saves_all_fields(tmp_path):
    path = tmp_path / "records.json"
    record = record_stage(path, "Develop", "coder", "python-tests", "haiku")
    assert record == {"stage": "Develop", "agent": "coder", "skill": "python-tests", "model": "haiku"}
    assert load_records(path) == [record]


def test_records_are_appended_in_order(tmp_path):
    path = tmp_path / "records.json"
    first = record_stage(path, "Design", "architect", "design", "sonnet")
    second = record_stage(path, "Test", "tester", "pytest", "haiku")
    assert load_records(path) == [first, second]


@pytest.mark.parametrize("stage", ["", "   "])
def test_empty_stage_is_rejected(tmp_path, stage):
    with pytest.raises(ValueError):
        record_stage(tmp_path / "records.json", stage, "a", "s", "m")


def test_load_returns_empty_list_when_no_file(tmp_path):
    assert load_records(tmp_path / "missing.json") == []


def test_load_raises_on_invalid_json(tmp_path):
    path = tmp_path / "records.json"
    path.write_text("{not json")
    with pytest.raises(json.JSONDecodeError):
        load_records(path)


def test_load_raises_on_empty_file(tmp_path):
    path = tmp_path / "records.json"
    path.write_bytes(b"")
    with pytest.raises(json.JSONDecodeError):
        load_records(path)


def test_load_returns_1000_records_in_order(tmp_path):
    path = tmp_path / "records.json"
    records = [
        {"stage": f"Stage {i}", "agent": "agent", "skill": "skill", "model": "model"}
        for i in range(1000)
    ]
    path.write_text(json.dumps(records))
    assert load_records(path) == records


def test_load_does_not_change_file(tmp_path):
    path = tmp_path / "records.json"
    record_stage(path, "Design", "architect", "design", "sonnet")
    before = path.read_bytes()
    load_records(path)
    assert path.read_bytes() == before
