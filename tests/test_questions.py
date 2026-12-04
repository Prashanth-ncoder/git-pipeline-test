import json

import pytest

from qa_pipeline import ask_question


def test_ask_question_creates_file_with_waiting_entry(tmp_path):
    path = tmp_path / "questions.json"
    entry = ask_question(path, "Develop", "Which branch?", {"branch": "main"})
    saved = json.loads(path.read_text())
    assert saved == [entry]
    assert entry["stage"] == "Develop"
    assert entry["text"] == "Which branch?"
    assert entry["fields"] == {"branch": "main"}
    assert entry["status"] == "waiting"
    assert entry["question_id"]


def test_ask_question_appends_after_existing_entries(tmp_path):
    path = tmp_path / "questions.json"
    first = ask_question(path, "Design", "First?", {})
    second = ask_question(path, "Test", "Second?", {})
    saved = json.loads(path.read_text())
    assert saved[0] == first
    assert saved[1] == second
    assert len(saved) == 2


def test_ask_question_accepts_empty_fields(tmp_path):
    path = tmp_path / "questions.json"
    entry = ask_question(path, "Develop", "No fields", {})
    assert entry["fields"] == {}
    assert entry["status"] == "waiting"


@pytest.mark.parametrize("stage", ["", "   "])
def test_ask_question_rejects_empty_stage(tmp_path, stage):
    path = tmp_path / "questions.json"
    with pytest.raises(ValueError):
        ask_question(path, stage, "text", {})
    assert not path.exists()
