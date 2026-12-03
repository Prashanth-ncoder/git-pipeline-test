"""Record which agent, skill and model were used for each stage of a story run."""

import json
import os
from pathlib import Path


def record_stage(path, stage, agent, skill, model):
    """Append one stage record to a JSON list file and return the new record.

    Raises ValueError if stage is empty or only whitespace.
    """
    if not stage or not stage.strip():
        raise ValueError("stage name must not be empty")
    record = {"stage": stage.strip(), "agent": agent, "skill": skill, "model": model}
    file = Path(path)
    records = json.loads(file.read_text()) if file.exists() else []
    records.append(record)
    tmp = file.with_name(file.name + ".tmp")
    tmp.write_text(json.dumps(records, indent=2))
    os.replace(tmp, file)
    return record


def load_records(path):
    """Return the list of stage records saved at path, or an empty list if none."""
    file = Path(path)
    return json.loads(file.read_text()) if file.exists() else []
