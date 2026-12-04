import json

import pytest

from qa_pipeline import ask_question, answer_question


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


def test_three_questions_keep_order_and_ids(tmp_path):
    path = tmp_path / "questions.json"
    asked = [ask_question(path, stage, f"Q{i}?", {}) for i, stage in enumerate(["Design", "Develop", "Test"])]
    saved = json.loads(path.read_text())
    assert [q["stage"] for q in saved] == ["Design", "Develop", "Test"]
    assert [q["question_id"] for q in saved] == [q["question_id"] for q in asked]
    assert len({q["question_id"] for q in saved}) == 3


def test_volume_of_questions_keeps_order_and_unique_ids(tmp_path):
    path = tmp_path / "questions.json"
    count = 500
    asked = [ask_question(path, "Develop", f"Q{i}?", {"n": i}) for i in range(count)]
    saved = json.loads(path.read_text())
    assert len(saved) == count
    assert [q["fields"]["n"] for q in saved] == list(range(count))
    assert len({q["question_id"] for q in saved}) == count
    assert all(q["status"] == "waiting" for q in saved)
    assert saved[-1]["question_id"] == asked[-1]["question_id"]


def test_answer_question_on_missing_file_raises(tmp_path):
    with pytest.raises(ValueError):
        answer_question(tmp_path / "missing.json", "any-id", "yes")
    assert not (tmp_path / "missing.json").exists()


def test_answer_question_unknown_id_leaves_file_unchanged(tmp_path):
    path = tmp_path / "questions.json"
    asked = ask_question(path, "Develop", "text", {})
    before = path.read_text()
    with pytest.raises(ValueError):
        answer_question(path, "no-such-id", "yes")
    assert path.read_text() == before
    assert json.loads(path.read_text())[0]["question_id"] == asked["question_id"]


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


def test_answer_question_records_answer_user_and_time(tmp_path):
    path = tmp_path / "questions.json"
    asked = ask_question(path, "Develop", "Which branch?", {"branch": "main"})
    answered = answer_question(path, asked["question_id"], "main")
    assert answered["answer"] == "main"
    assert answered["status"] == "answered"
    assert answered["answered_by"]
    assert answered["answered_at"].endswith("+00:00")
    assert json.loads(path.read_text()) == [answered]


def test_answer_question_keeps_other_entries(tmp_path):
    path = tmp_path / "questions.json"
    first = ask_question(path, "Design", "First?", {})
    second = ask_question(path, "Test", "Second?", {})
    answer_question(path, second["question_id"], "yes")
    saved = json.loads(path.read_text())
    assert saved[0] == first
    assert saved[1]["status"] == "answered"


@pytest.mark.parametrize("answer", ["", "   "])
def test_answer_question_rejects_empty_answer(tmp_path, answer):
    path = tmp_path / "questions.json"
    asked = ask_question(path, "Develop", "text", {})
    with pytest.raises(ValueError):
        answer_question(path, asked["question_id"], answer)
    saved = json.loads(path.read_text())[0]
    assert saved["status"] == "waiting"
    assert "answer" not in saved
    assert "answered_by" not in saved
    assert "answered_at" not in saved


def test_answer_question_rejects_unknown_id(tmp_path):
    path = tmp_path / "questions.json"
    ask_question(path, "Develop", "text", {})
    with pytest.raises(ValueError):
        answer_question(path, "no-such-id", "yes")


def test_answer_question_refuses_second_answer(tmp_path):
    path = tmp_path / "questions.json"
    asked = ask_question(path, "Develop", "text", {})
    answer_question(path, asked["question_id"], "first")
    with pytest.raises(ValueError):
        answer_question(path, asked["question_id"], "second")
    assert json.loads(path.read_text())[0]["answer"] == "first"
