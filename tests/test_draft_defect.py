import json

import pytest

from qa_pipeline import draft_defect


def test_draft_defect_saves_all_fields(tmp_path):
    path = tmp_path / "defects.json"
    record = draft_defect(path, "test_login", ["open page", "click"], "boom", "QT-50")
    assert record == {
        "test_name": "test_login",
        "steps": ["open page", "click"],
        "log": "boom",
        "linked_story": "QT-50",
    }
    assert json.loads(path.read_text()) == [record]


def test_defects_are_appended_in_order(tmp_path):
    path = tmp_path / "defects.json"
    draft_defect(path, "a", ["s"], "l", "QT-1")
    draft_defect(path, "b", ["s"], "l", "QT-2")
    assert [d["test_name"] for d in json.loads(path.read_text())] == ["a", "b"]


def test_many_defects_are_all_saved(tmp_path):
    path = tmp_path / "defects.json"
    for i in range(200):
        draft_defect(path, f"t{i}", ["s"], "l", "QT-50")
    assert len(json.loads(path.read_text())) == 200


@pytest.mark.parametrize("steps", [[], "", "   ", None])
def test_empty_steps_is_rejected(tmp_path, steps):
    path = tmp_path / "defects.json"
    with pytest.raises(ValueError):
        draft_defect(path, "t", steps, "l", "QT-50")
    assert not path.exists()
