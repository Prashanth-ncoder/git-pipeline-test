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


def test_approval_on_a_later_version_does_not_unblock_an_earlier_unapproved_one():
    # Version 3 approved, version 2 not: version 3 is the newest approved, so 3 is chosen.
    chosen, blocked = pick_approved_version("skill", [1, 2, 3], approved={3})
    assert chosen == 3
    assert blocked == []


def test_refusal_error_names_the_agent_for_skills_too():
    with pytest.raises(LookupError, match="skill"):
        pick_approved_version("skill", [4], approved=set())


def test_volume_of_stage_records_round_trips_in_order(tmp_path):
    path = tmp_path / "records.json"
    for index in range(500):
        record_stage(path, f"Stage {index}", "coder", "python-tests", "haiku", version=index + 1)
    records = load_records(path)
    assert len(records) == 500
    assert records[0]["stage"] == "Stage 0"
    assert records[-1]["stage"] == "Stage 499"
    assert [r["version"] for r in records] == list(range(1, 501))


def test_volume_of_versions_picks_newest_approved_and_blocks_the_rest():
    versions = list(range(1, 1001))
    chosen, blocked = pick_approved_version("coder", versions, approved={10, 500, 999})
    assert chosen == 999
    assert blocked == [1000]


def test_failed_write_leaves_existing_records_intact(tmp_path, monkeypatch):
    path = tmp_path / "records.json"
    record_stage(path, "Develop", "coder", "python-tests", "haiku")
    before = load_records(path)

    def boom(src, dst):
        raise OSError("disk full")

    monkeypatch.setattr("qa_pipeline.record.os.replace", boom)
    with pytest.raises(OSError):
        record_stage(path, "Test", "tester", "pytest", "haiku")
    assert load_records(path) == before
    assert not list(tmp_path.glob("records.json.*.tmp"))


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
