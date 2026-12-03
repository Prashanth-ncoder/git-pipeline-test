"""Record which agent, skill and model were used for each stage of a story run."""

import json
import os
import tempfile
from pathlib import Path


def record_stage(path, stage, agent, skill, model):
    """Append one stage record to a JSON list file and return the new record.

    Raises ValueError if stage is not a string, or is empty or only whitespace.
    The file is replaced atomically, so a crash mid-write cannot truncate it.
    """
    if not isinstance(stage, str) or not stage.strip():
        raise ValueError("stage name must be a non-empty string")
    record = {"stage": stage.strip(), "agent": agent, "skill": skill, "model": model}
    file = Path(path)
    records = json.loads(file.read_text()) if file.exists() else []
    records.append(record)
    data = json.dumps(records, indent=2)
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
    return record


def load_records(path):
    """Return the list of stage records saved at path, or an empty list if none."""
    file = Path(path)
    return json.loads(file.read_text()) if file.exists() else []
