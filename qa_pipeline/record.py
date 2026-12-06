"""Record which agent, skill and model were used for each stage of a story run."""

import json
from pathlib import Path


def record_stage(path, stage, agent, skill, model):
    """Append one stage record to a JSON list file and return the new record.

    Raises ValueError if stage is empty or only whitespace.
    """
    if not stage or not stage.strip():
        raise ValueError("stage name must not be empty")
    record = {"stage": stage.strip(), "agent": agent, "skill": skill, "model": model}
    file = Path(path)
    records = _read_records(file)
    records.append(record)
    file.write_text(json.dumps(records, indent=2))
    return record


def load_records(path):
    """Return the list of stage records saved at path, or an empty list if none."""
    return _read_records(Path(path))


def _read_records(file):
    return json.loads(file.read_text()) if file.exists() else []
