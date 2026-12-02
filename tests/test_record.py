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


@pytest.mark.parametrize("stage", ["", "   "])
def test_empty_stage_is_rejected(tmp_path, stage):
    with pytest.raises(ValueError):
        record_stage(tmp_path / "records.json", stage, "a", "s", "m")


def test_rejected_stage_writes_nothing(tmp_path):
    path = tmp_path / "records.json"
    record_stage(path, "Design", "architect", "design", "sonnet")
    before = path.read_text()
    with pytest.raises(ValueError):
        record_stage(path, "  ", "a", "s", "m")
    assert path.read_text() == before


def test_single_character_stage_is_accepted(tmp_path):
    record = record_stage(tmp_path / "records.json", "x", "a", "s", "m")
    assert record["stage"] == "x"


def test_stored_stage_is_stripped_and_other_fields_kept_as_given(tmp_path):
    path = tmp_path / "records.json"
    record_stage(path, "  Test  ", "Agent X", "Skill Y", "model-z")
    assert load_records(path) == [
        {"stage": "Test", "agent": "Agent X", "skill": "Skill Y", "model": "model-z"}
    ]


def test_volume_1000_sequential_records_keep_order(tmp_path):
    path = tmp_path / "records.json"
    for i in range(1000):
        record_stage(path, f"Stage {i}", "agent", "skill", "model")
    records = load_records(path)
    assert len(records) == 1000
    assert [r["stage"] for r in records] == [f"Stage {i}" for i in range(1000)]


def test_load_returns_empty_list_when_no_file(tmp_path):
    assert load_records(tmp_path / "missing.json") == []


def test_load_returns_empty_list_when_file_holds_empty_list(tmp_path):
    path = tmp_path / "records.json"
    path.write_text("[]")
    assert load_records(path) == []


def test_load_raises_on_invalid_json(tmp_path):
    path = tmp_path / "records.json"
    path.write_text("not json")
    with pytest.raises(ValueError):
        load_records(path)
