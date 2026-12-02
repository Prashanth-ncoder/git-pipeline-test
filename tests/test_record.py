import json

import pytest

from qa_pipeline import load_records, record_stage


def test_record_stage_saves_all_fields(tmp_path):
    path = tmp_path / "records.json"
    record = record_stage(path, "Develop", "coder", "python-tests", "haiku")
    assert record == {
        "stage": "Develop",
        "agent": "coder",
        "skill": "python-tests",
        "model": "haiku",
    }
    assert load_records(path) == [record]


def test_records_are_appended_in_order(tmp_path):
    path = tmp_path / "records.json"
    record_stage(path, "Design", "architect", "design", "sonnet")
    record_stage(path, "Test", "tester", "pytest", "haiku")
    stages = [r["stage"] for r in load_records(path)]
    assert stages == ["Design", "Test"]


@pytest.mark.parametrize("stage", ["", "   "])
def test_empty_stage_is_rejected(tmp_path, stage):
    path = tmp_path / "records.json"
    with pytest.raises(ValueError):
        record_stage(path, stage, "a", "s", "m")
    assert not path.exists()


def test_none_stage_is_rejected(tmp_path):
    path = tmp_path / "records.json"
    with pytest.raises(ValueError):
        record_stage(path, None, "a", "s", "m")
    assert not path.exists()


@pytest.mark.parametrize("stage", ["", "   ", None])
def test_rejected_stage_leaves_existing_file_unchanged(tmp_path, stage):
    path = tmp_path / "records.json"
    saved = record_stage(path, "Design", "architect", "design", "sonnet")
    before = path.read_text()
    with pytest.raises(ValueError):
        record_stage(path, stage, "a", "s", "m")
    assert path.read_text() == before
    assert load_records(path) == [saved]


def test_single_character_stage_is_accepted(tmp_path):
    path = tmp_path / "records.json"
    record = record_stage(path, "A", "a", "s", "m")
    assert load_records(path) == [record]
    assert record["stage"] == "A"


def test_load_returns_empty_list_when_no_file(tmp_path):
    assert load_records(tmp_path / "missing.json") == []


def test_stage_name_is_stripped_before_saving(tmp_path):
    path = tmp_path / "records.json"
    record = record_stage(path, "  Develop  ", "coder", "python-tests", "haiku")
    assert record["stage"] == "Develop"
    assert load_records(path)[0]["stage"] == "Develop"


def test_missing_parent_folder_raises_and_creates_no_file(tmp_path):
    path = tmp_path / "no_such_dir" / "records.json"
    with pytest.raises(FileNotFoundError):
        record_stage(path, "Develop", "coder", "python-tests", "haiku")
    assert not path.parent.exists()
    assert not path.exists()


def test_load_raises_on_invalid_json(tmp_path):
    path = tmp_path / "records.json"
    path.write_text("not json {")
    with pytest.raises(json.JSONDecodeError):
        load_records(path)


def test_load_returns_two_saved_records_in_call_order(tmp_path):
    path = tmp_path / "records.json"
    first = record_stage(path, "Design", "architect", "design", "sonnet")
    second = record_stage(path, "Test", "tester", "pytest", "haiku")
    assert load_records(path) == [first, second]


def test_thousand_calls_keep_all_records_in_order(tmp_path):
    path = tmp_path / "records.json"
    for i in range(1000):
        record_stage(path, f"Stage {i}", "coder", "python-tests", "haiku")
    stages = [r["stage"] for r in load_records(path)]
    assert len(stages) == 1000
    assert stages == [f"Stage {i}" for i in range(1000)]
