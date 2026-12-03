import json
import pytest

from qa_pipeline import record_stage, load_records


def test_record_stage_saves_all_fields(tmp_path):
    path = tmp_path / "records.json"
    record = record_stage(path, "Develop", "coder", "python-tests", "haiku")
    assert record == {"stage": "Develop", "agent": "coder", "skill": "python-tests", "model": "haiku"}
    assert load_records(path) == [record]


def test_stage_name_is_stripped_when_saved(tmp_path):
    record = record_stage(tmp_path / "records.json", "  Develop  ", "a", "s", "m")
    assert record["stage"] == "Develop"
    assert load_records(tmp_path / "records.json")[0]["stage"] == "Develop"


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


def test_load_rejects_corrupt_json(tmp_path):
    path = tmp_path / "records.json"
    path.write_text("{not json")
    with pytest.raises(json.JSONDecodeError):
        load_records(path)


def test_record_stage_rejects_corrupt_existing_file(tmp_path):
    path = tmp_path / "records.json"
    path.write_text("[truncated")
    with pytest.raises(json.JSONDecodeError):
        record_stage(path, "Develop", "a", "s", "m")


def test_record_stage_leaves_no_temp_file(tmp_path):
    path = tmp_path / "records.json"
    record_stage(path, "Develop", "a", "s", "m")
    assert sorted(p.name for p in tmp_path.iterdir()) == ["records.json"]


def test_volume_of_records_is_kept_in_order(tmp_path):
    path = tmp_path / "records.json"
    for i in range(500):
        record_stage(path, f"Stage{i}", "a", "s", "m")
    stages = [r["stage"] for r in load_records(path)]
    assert len(stages) == 500
    assert stages == [f"Stage{i}" for i in range(500)]
