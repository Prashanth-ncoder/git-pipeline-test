"""Save structured questions from a story run, so a run that needs a person can pause on one."""

import json
import uuid
from pathlib import Path

WAITING = "waiting"


def _load(file):
    return json.loads(file.read_text()) if file.exists() else []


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
    file.write_text(json.dumps(questions, indent=2))
    return entry
