"""Build a plain-text report from stage records."""

from collections import Counter

from .record import load_records

EMPTY_REPORT = "No stages recorded."


def build_report(records):
    """Return a text report: one numbered line per stage, then totals per model."""
    if not records:
        return EMPTY_REPORT
    lines = []
    models = Counter()
    for number, record in enumerate(records, start=1):
        values = {
            key: record.get(key) or "-" for key in ("stage", "agent", "skill", "model")
        }
        models[values["model"]] += 1
        lines.append(
            f"{number}. {values['stage']} "
            f"(agent={values['agent']}, skill={values['skill']}, model={values['model']})"
        )
    lines.append("")
    lines.append(f"Total stages: {len(records)}")
    lines.append("By model:")
    lines.extend(f"  {model}: {count}" for model, count in sorted(models.items()))
    return "\n".join(lines)


def report_file(path):
    """Return the report for the stage records saved at path."""
    return build_report(load_records(path))
