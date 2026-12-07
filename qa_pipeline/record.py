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
    records = json.loads(file.read_text()) if file.exists() else []
    records.append(record)
    file.write_text(json.dumps(records, indent=2))
    return record


def draft_defect(path, test_name, steps, log, linked_story):
    """Append one draft defect to a JSON list file and return the new record.

    Raises ValueError if steps is None, empty or only whitespace.
    """
    if steps is None or not (steps.strip() if isinstance(steps, str) else steps):
        raise ValueError("steps must not be empty")
    record = {"test_name": test_name, "steps": steps, "log": log, "linked_story": linked_story}
    file = Path(path)
    defects = json.loads(file.read_text()) if file.exists() else []
    defects.append(record)
    file.write_text(json.dumps(defects, indent=2))
    return record


def load_records(path):
    """Return the list of stage records saved at path, or an empty list if none."""
    file = Path(path)
    return json.loads(file.read_text()) if file.exists() else []
