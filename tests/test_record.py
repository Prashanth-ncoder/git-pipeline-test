import pytest

from qa_pipeline import pick_approved_version, record_stage, load_records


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


def test_unapproved_only_version_is_refused_by_name():
    with pytest.raises(LookupError, match="coder.*unapproved versions \\[1, 2\\]"):
        pick_approved_version("coder", [1, 2], approved=set())


def test_empty_version_list_is_refused():
    with pytest.raises(LookupError):
        pick_approved_version("coder", [], approved={1})


@pytest.mark.parametrize(
    "versions, approved, chosen, blocked",
    [
        ([1, 2, 3], {1, 2}, 2, [3]),
        ([1, 2], {5}, None, None),
    ],
)
def test_newest_approved_wins_and_unknown_approvals_are_ignored(versions, approved, chosen, blocked):
    if chosen is None:
        with pytest.raises(LookupError):
            pick_approved_version("coder", versions, approved)
    else:
        assert pick_approved_version("coder", versions, approved) == (chosen, blocked)


def test_record_without_optional_fields_has_no_version_keys(tmp_path):
    record = record_stage(tmp_path / "records.json", "Test", "tester", "pytest", "haiku")
    assert "version" not in record
    assert "blocked" not in record


def test_unapproved_edit_falls_back_to_previous_approved_version():
    chosen, blocked = pick_approved_version("coder", [1, 2], approved={1})
    assert chosen == 1
    assert blocked == [2]


def test_version_three_saved_after_approved_version_two_is_blocked():
    chosen, blocked = pick_approved_version("coder", [1, 2, 3], approved={2})
    assert chosen == 2
    assert blocked == [3]


def test_record_stage_stores_version_and_blocked_when_given(tmp_path):
    path = tmp_path / "records.json"
    record = record_stage(path, "Develop", "coder", "python-tests", "haiku", version=2, blocked=[3])
    assert record["version"] == 2
    assert record["blocked"] == [3]
    assert load_records(path) == [record]
