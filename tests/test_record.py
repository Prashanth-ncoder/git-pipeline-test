import pytest

from qa_pipeline import latest_for_stage, load_records, record_stage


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


@pytest.fixture
def stage_file(tmp_path):
    path = tmp_path / "records.json"
    record_stage(path, "Develop", "a1", "s", "m")
    record_stage(path, "Test", "a2", "s", "m")
    record_stage(path, "Develop", "a3", "s", "m")
    return path


def test_latest_returns_last_matching_record(stage_file):
    assert latest_for_stage(stage_file, "Develop")["agent"] == "a3"


@pytest.mark.parametrize("stage", [" develop ", "DEVELOP", "dEvElOp"])
def test_latest_ignores_case_and_spaces(stage_file, stage):
    assert latest_for_stage(stage_file, stage) == latest_for_stage(stage_file, "Develop")
    assert latest_for_stage(stage_file, stage)["agent"] == "a3"


def test_latest_returns_none_for_unknown_stage(stage_file):
    assert latest_for_stage(stage_file, "Deploy") is None


def test_latest_returns_none_when_no_file(tmp_path):
    assert latest_for_stage(tmp_path / "missing.json", "Develop") is None


@pytest.mark.parametrize("stage", ["", "   "])
def test_latest_rejects_empty_stage(stage_file, stage):
    with pytest.raises(ValueError, match="stage must not be empty"):
        latest_for_stage(stage_file, stage)


def test_latest_rejects_empty_stage_even_without_file(tmp_path):
    with pytest.raises(ValueError):
        latest_for_stage(tmp_path / "missing.json", "")


def test_latest_with_many_records(tmp_path):
    path = tmp_path / "records.json"
    for i in range(500):
        record_stage(path, "Develop" if i % 2 == 0 else "Test", f"a{i}", "s", "m")
    assert latest_for_stage(path, "develop")["agent"] == "a498"
    assert latest_for_stage(path, "test")["agent"] == "a499"
