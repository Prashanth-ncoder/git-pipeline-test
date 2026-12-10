"""Record which agent, skill and model were used for each stage of a story run."""

import json
import os
import tempfile
from pathlib import Path


def record_stage(path, stage, agent, skill, model):
    """Append one stage record to a JSON list file and return the new record.

    Raises ValueError if stage, agent, skill or model is empty or only whitespace.
    The file is replaced atomically, so a failed write leaves the old file intact.
    """
    if not stage or not stage.strip():
        raise ValueError("stage name must not be empty")
    for label, value in (("agent", agent), ("skill", skill), ("model", model)):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("%s must be a non-empty string" % label)
    record = {
        "stage": stage.strip(),
        "agent": agent.strip(),
        "skill": skill.strip(),
        "model": model.strip(),
    }
    file = Path(path)
    records = _read_records(file)
    records.append(record)
    file.parent.mkdir(parents=True, exist_ok=True)
    _write_atomic(file, json.dumps(records, indent=2))
    return record


def _write_atomic(file, text):
    """Write text to a temp file in the same folder, then move it over file."""
    fd, tmp_name = tempfile.mkstemp(dir=str(file.parent), prefix=file.name + ".", suffix=".tmp")
    try:
        with os.fdopen(fd, "w") as handle:
            handle.write(text)
        os.replace(tmp_name, file)
    except BaseException:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise


def load_records(path):
    """Return the list of stage records saved at path, or an empty list if none."""
    return _read_records(Path(path))


def _read_records(file):
    """Read the record list from file; missing or blank file gives an empty list.

    Raises ValueError if the file holds invalid JSON or JSON that is not a list.
    """
    if not file.exists():
        return []
    text = file.read_text()
    if not text.strip():
        return []
    try:
        records = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"{file} does not contain valid JSON: {exc}") from exc
    if not isinstance(records, list):
        raise ValueError(f"{file} must contain a JSON list of records")
    return records


def count_records(path):
    """Return how many stage records are saved at path, or 0 if the file does not exist."""
    return len(_read_records(Path(path)))
