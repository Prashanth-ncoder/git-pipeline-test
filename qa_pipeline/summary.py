"""Summarize the stage records saved by `record_stage`."""

from qa_pipeline.record import load_records


def summarize_stages(path):
    """Return total, per-stage counts and the sorted unique models at path."""
    records = load_records(path)
    by_stage = {}
    models = set()
    for record in records:
        stage = record.get("stage")
        by_stage[stage] = by_stage.get(stage, 0) + 1
        model = record.get("model")
        if model is not None:
            models.add(model)
    return {"total": len(records), "by_stage": by_stage, "models": sorted(models)}
