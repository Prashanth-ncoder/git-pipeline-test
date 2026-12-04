"""Save structured questions from a story run, so a run that needs a person can pause on one."""

import getpass
import json
import os
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path

WAITING = "waiting"
ANSWERED = "answered"


def _load(file):
    return json.loads(file.read_text()) if file.exists() else []


def _save(file, questions):
    """Write the list to a temp file in the same folder, then replace the target atomically.

    The temp file is removed if the write fails, so no partial copy is left behind.
    """
    data = json.dumps(questions, indent=2)
    fd, tmp_name = tempfile.mkstemp(dir=file.parent, prefix=file.name, suffix=".tmp")
    try:
        with os.fdopen(fd, "w") as tmp:
            tmp.write(data)
            tmp.flush()
            os.fsync(tmp.fileno())
        os.replace(tmp_name, file)
    except BaseException:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise


def _user():
    try:
        return getpass.getuser()
    except (OSError, KeyError):
        return "unknown"


def ask_question(path, stage, text, fields):
    """Append a waiting question to a JSON list file and return the saved entry.

    Raises ValueError if stage is empty or only whitespace.
    """
    if not stage or not stage.strip():
        raise ValueError("stage name must not be empty")
    entry = {
        "question_id": uuid.uuid4().hex,
        "stage": stage.strip(),
        "text": text,
        "fields": fields,
        "status": WAITING,
    }
    file = Path(path)
    questions = _load(file)
    questions.append(entry)
    _save(file, questions)
    return entry


def answer_question(path, question_id, answer):
    """Record an answer to a waiting question and return the updated entry.

    Records the answer, the user (from getpass.getuser()) and the UTC time in ISO 8601.
    Raises ValueError if the answer is empty, the question_id is unknown, or the
    question has already been answered.
    """
    if not answer or not str(answer).strip():
        raise ValueError("answer must not be empty")
    file = Path(path)
    questions = _load(file)
    for entry in questions:
        if entry["question_id"] == question_id:
            if entry["status"] != WAITING:
                raise ValueError(f"question {question_id} has already been answered")
            entry["answer"] = answer
            entry["answered_by"] = _user()
            entry["answered_at"] = datetime.now(timezone.utc).isoformat()
            entry["status"] = ANSWERED
            _save(file, questions)
            return entry
    raise ValueError(f"unknown question_id {question_id}")
