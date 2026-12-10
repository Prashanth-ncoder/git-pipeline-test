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


def test_count_records_returns_zero_when_no_file(tmp_path):
    assert count_records(tmp_path / "missing.json") == 0


def test_count_records_matches_number_of_saved_records(tmp_path):
    path = tmp_path / "records.json"
    record_stage(path, "Design", "architect", "design", "sonnet")
    record_stage(path, "Test", "tester", "pytest", "haiku")
    assert count_records(path) == 2


def test_count_records_accepts_str_path(tmp_path):
    path = tmp_path / "records.json"
    record_stage(path, "Develop", "coder", "python-tests", "haiku")
    assert count_records(str(path)) == 1


def test_count_records_returns_zero_for_empty_list(tmp_path):
    path = tmp_path / "records.json"
    path.write_text("[]")
    assert count_records(path) == 0


def test_count_records_raises_on_corrupt_json(tmp_path):
    path = tmp_path / "records.json"
    path.write_text("{not json")
    with pytest.raises(json.JSONDecodeError):
        count_records(path)


def test_count_records_does_not_create_file_when_missing(tmp_path):
    path = tmp_path / "missing.json"
    assert count_records(path) == 0
    assert not path.exists()


def test_count_records_leaves_file_unchanged(tmp_path):
    path = tmp_path / "records.json"
    record_stage(path, "Develop", "coder", "python-tests", "haiku")
    before = path.read_text()
    count_records(path)
    assert path.read_text() == before


def test_count_records_equals_len_of_load_records(tmp_path):
    path = tmp_path / "records.json"
    record_stage(path, "Design", "architect", "design", "sonnet")
    assert count_records(path) == len(load_records(path))


def test_count_records_handles_volume_of_1000(tmp_path):
    path = tmp_path / "records.json"
    path.write_text(json.dumps([{"stage": f"S{i}", "agent": "a", "skill": "s", "model": "m"} for i in range(1000)]))
    assert count_records(path) == 1000
