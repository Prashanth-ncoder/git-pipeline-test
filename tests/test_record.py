import json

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
    assert record == {"stage": "Develop", "agent": "coder", "skill": "python-tests", "model": "haiku"}
    assert load_records(path) == [record]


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


@pytest.mark.parametrize("stage", ["", "   ", "\t\n", None])
def test_empty_stage_is_rejected(tmp_path, stage):
    path = tmp_path / "records.json"
    with pytest.raises(ValueError):
        record_stage(path, stage, "a", "s", "m")
    assert not path.exists()


def test_rejected_stage_leaves_existing_record_unchanged(tmp_path):
    path = tmp_path / "records.json"
    record_stage(path, "Design", "architect", "design", "sonnet")
    before = path.read_bytes()
    with pytest.raises(ValueError):
        record_stage(path, "", "coder", "python-tests", "haiku")
    assert path.read_bytes() == before


def test_one_character_stage_is_accepted(tmp_path):
    path = tmp_path / "records.json"
    record = record_stage(path, "A", "a", "s", "m")
    assert record["stage"] == "A"
    assert load_records(path)[0]["stage"] == "A"


def test_record_stage_raises_when_parent_folder_is_missing(tmp_path):
    path = tmp_path / "no_such_folder" / "records.json"
    with pytest.raises(FileNotFoundError):
        record_stage(path, "Develop", "coder", "python-tests", "haiku")
    assert not path.exists()


def test_load_returns_empty_list_when_no_file(tmp_path):
    assert load_records(tmp_path / "missing.json") == []


def test_load_raises_on_invalid_json(tmp_path):
    path = tmp_path / "records.json"
    path.write_text("{not json")
    with pytest.raises(json.JSONDecodeError):
        load_records(path)


def test_load_thousand_records_in_call_order(tmp_path):
    path = tmp_path / "records.json"
    for i in range(1000):
        record_stage(path, f"Stage {i}", "coder", "python-tests", "haiku")
    stages = [r["stage"] for r in load_records(path)]
    assert stages == [f"Stage {i}" for i in range(1000)]


def test_load_raises_on_zero_byte_file(tmp_path):
    path = tmp_path / "records.json"
    path.write_bytes(b"")
    with pytest.raises(json.JSONDecodeError):
        load_records(path)


def test_load_leaves_file_bytes_unchanged(tmp_path):
    path = tmp_path / "records.json"
    record_stage(path, "Design", "architect", "design", "sonnet")
    before = path.read_bytes()
    load_records(path)
    assert path.read_bytes() == before
