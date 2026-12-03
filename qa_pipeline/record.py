"""Record which agent, skill and model were used for each stage of a story run."""

import json
from pathlib import Path


def pick_approved_version(name, versions, approved):
    """Return (chosen, blocked) for the agent or skill called name.

    versions lists the version numbers in the order they were saved; approved is
    the set of version numbers with a recorded approval. The newest approved
    version is used, and every version saved after it is blocked. Raises
    LookupError naming name when no version is approved, so nothing falls back
    silently.
    """
    chosen_index = None
    for index, version in enumerate(versions):
        if version in approved:
            chosen_index = index
    if chosen_index is None:
        raise LookupError(f"no approved version of {name}; saved versions {list(versions)} are all unapproved")
    return versions[chosen_index], list(versions[chosen_index + 1 :])


def record_stage(path, stage, agent, skill, model, *, version=None, blocked=None):
    """Append one stage record to a JSON list file and return the new record.

    version and blocked are optional; when given they are stored on the record,
    so records written without them keep their original shape.
    Raises ValueError if stage is empty or only whitespace.
    """
    if not stage or not stage.strip():
        raise ValueError("stage name must not be empty")
    record = {"stage": stage.strip(), "agent": agent, "skill": skill, "model": model}
    if version is not None:
        record["version"] = version
    if blocked is not None:
        record["blocked"] = list(blocked)
    file = Path(path)
    records = json.loads(file.read_text()) if file.exists() else []
    records.append(record)
    file.write_text(json.dumps(records, indent=2))
    return record


def load_records(path):
    """Return the list of stage records saved at path, or an empty list if none."""
    file = Path(path)
    return json.loads(file.read_text()) if file.exists() else []
