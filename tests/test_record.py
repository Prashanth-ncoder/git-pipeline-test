import pytest

from qa_pipeline import load_records, record_stage, records_for_stage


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


def _seed(path, stages):
    return [record_stage(path, s, "a-" + str(i), "s", "m") for i, s in enumerate(stages)]


def test_records_for_stage_returns_matches_in_saved_order(tmp_path):
    path = tmp_path / "records.json"
    saved = _seed(path, ["Develop", "Test", "Develop"])
    assert records_for_stage(path, "Develop") == [saved[0], saved[2]]


def test_records_for_stage_no_match_returns_empty_list(tmp_path):
    path = tmp_path / "records.json"
    _seed(path, ["Develop", "Test"])
    assert records_for_stage(path, "Design") == []


def test_records_for_stage_missing_file_returns_empty_list(tmp_path):
    assert records_for_stage(tmp_path / "missing.json", "Develop") == []


def test_records_for_stage_is_case_sensitive(tmp_path):
    path = tmp_path / "records.json"
    _seed(path, ["Develop"])
    assert records_for_stage(path, "develop") == []


def test_records_for_stage_many_records(tmp_path):
    path = tmp_path / "records.json"
    _seed(path, ["Develop", "Test"] * 500)
    result = records_for_stage(path, "Test")
    assert len(result) == 500
    assert all(r["stage"] == "Test" for r in result)
