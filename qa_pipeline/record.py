"""Record which agent, skill and model were used for each stage of a story run."""

import json
from pathlib import Path


def record_stage(path, stage, agent, skill, model):
    """Append one stage record to a JSON list file and return the new record.

    Raises ValueError if stage is not a string, or is empty or only whitespace.
    """
    if not isinstance(stage, str):
        raise ValueError("stage name must be a string")
    if not stage.strip():
        raise ValueError("stage name must not be empty")
    record = {"stage": stage.strip(), "agent": agent, "skill": skill, "model": model}
    file = Path(path)
    records = _read_records(file)
    records.append(record)
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(json.dumps(records, indent=2))
    return record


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
