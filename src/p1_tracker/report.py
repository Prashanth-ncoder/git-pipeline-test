"""Render bug records as a Markdown report."""

from __future__ import annotations

from collections.abc import Iterable

from p1_tracker.models import Bug


def render_markdown(bugs: Iterable[Bug], heading: str = "P1 bug report") -> str:
    """Return a Markdown report: a summary table, then one section per bug."""
    items = list(bugs)
    lines = [f"# {heading}", "", "## Summary", "", "| ID | Status | Area | Title |", "| --- | --- | --- | --- |"]
    for bug in items:
        lines.append(f"| {bug.bug_id} | {bug.status.value} | {bug.area or '-'} | {bug.title} |")
    for bug in items:
        lines += ["", f"## {bug.bug_id}: {bug.title}", "", f"**Status:** {bug.status.value}"]
        if bug.area:
            lines.append(f"**Area:** {bug.area}")
        if bug.steps:
            lines += ["", "**Steps**"] + [f"{n}. {step}" for n, step in enumerate(bug.steps, start=1)]
        if bug.expected:
            lines += ["", f"**Expected:** {bug.expected}"]
        if bug.actual:
            lines += ["", f"**Actual:** {bug.actual}"]
        if bug.evidence:
            lines += ["", f"**Evidence:** {bug.evidence}"]
    return "\n".join(lines) + "\n"
