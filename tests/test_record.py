import pytest

from qa_pipeline import record_stage, load_records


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


@pytest.mark.parametrize("stage", ["", "   ", None, 5])
def test_invalid_stage_is_rejected_and_nothing_written(tmp_path, stage):
    path = tmp_path / "records.json"
    with pytest.raises(ValueError):
        record_stage(path, stage, "a", "s", "m")
    assert not path.exists()


def test_stage_whitespace_is_stripped(tmp_path):
    path = tmp_path / "records.json"
    record = record_stage(path, "  Develop  ", "a", "s", "m")
    assert record["stage"] == "Develop"
    assert load_records(path)[0]["stage"] == "Develop"


def test_no_temp_files_left_after_write(tmp_path):
    path = tmp_path / "records.json"
    record_stage(path, "Design", "a", "s", "m")
    assert sorted(p.name for p in tmp_path.iterdir()) == ["records.json"]


def test_load_returns_empty_list_when_no_file(tmp_path):
    assert load_records(tmp_path / "missing.json") == []


def test_append_keeps_existing_records(tmp_path):
    path = tmp_path / "records.json"
    first = record_stage(path, "Design", "architect", "design", "sonnet")
    record_stage(path, "Test", "tester", "pytest", "haiku")
    assert load_records(path)[0] == first


def test_corrupt_file_is_not_overwritten(tmp_path):
    path = tmp_path / "records.json"
    path.write_text("{not json")
    with pytest.raises(ValueError):
        record_stage(path, "Develop", "coder", "python-tests", "haiku")
    assert path.read_text() == "{not json"


def test_volume_of_records_is_all_kept_in_order(tmp_path):
    path = tmp_path / "records.json"
    count = 500
    for i in range(count):
        record_stage(path, f"stage-{i}", "agent", "skill", "model")
    records = load_records(path)
    assert len(records) == count
    assert [r["stage"] for r in records] == [f"stage-{i}" for i in range(count)]
