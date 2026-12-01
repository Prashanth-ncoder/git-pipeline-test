"""Build docs/p1-bugs.md from the P1 records below.

Run from the repo root after installing the package:
    python examples/build_report.py
"""

from pathlib import Path

from p1_tracker import Bug, Status, render_markdown

BUGS = [
    Bug(
        "SEDE-801", "Stages shown as done with missing work or no checks", Status.FAIL, area="Story pipeline",
        steps=("Run QT-20 to the end", "Check Develop and Check CI on PR #16", "Run QT-24 and check Check CI on PR #17"),
        expected="A stage that did not build all its work, or has no checks, is not shown as done.",
        actual="Both stages show done.",
        evidence="Run ids ses_jira-QT-20 and ses_jira-QT-24; PR #16 and PR #17.",
    ),
    Bug(
        "SEDE-802", "Sub-tasks created as Stories under an Epic parent", Status.FAIL, area="Jira sub-tasks",
        steps=("Run a story whose parent is an Epic (QT-5, QT-6)", "Check the issues created in Jira"),
        expected="Sub-tasks are created as Subtask type under the parent, or the run stops with a clear error.",
        actual="Jira refused Subtask under the Epic; the run created Stories (QT-7 to QT-10).",
    ),
    Bug(
        "SEDE-810", "Run on a finished story resumes the old session", Status.FAIL, area="Stories / Runs",
        steps=("Select only QT-11 (Step 10 of 10: Close)", "Click Run end to end once", "Check the Runs tab"),
        expected="A new run starts, or a clear prompt says the earlier run will be reopened.",
        actual="No new run record; the old QT-11 row changes to Running and its cost rises ($0.45 to $0.46).",
    ),
    Bug(
        "SEDE-810 (extra)", "Finished story still shows as Running", Status.FAIL, area="Stories page",
        steps=("Let QT-11 finish", "Open the story page and the Stories list later"),
        expected="The story shows its finished or waiting state.",
        actual="Story page shows Running; the list flips between Running and Needs you with no click.",
    ),
    Bug(
        "SEDE-507", "Workspace says ready while work is unsaved; push refused", Status.PARTLY, area="Workspace save",
        steps=("Open the Workspace on main", "Read the status bar", "Click Check push"),
        expected="Status matches unsaved work; push succeeds or shows a clear error.",
        actual="Status shows ready with 2 unpushed commits; push refused for a non-feature branch.",
    ),
    Bug(
        "SEDE-779", "Bulk run starts with no confirmation", Status.PARTLY, area="Stories bulk run",
        steps=("Select QT-11 and QT-12", "Click Run end to end once"),
        expected="A confirmation shows how many stories will run; a second click does not duplicate runs.",
        actual="No confirmation; 2 runs started at once. Duplicate-click behaviour not yet tested.",
    ),
    Bug(
        "SEDE-798", "Stories list does not name the waiting stage", Status.PARTLY, area="Stories list",
        steps=("Open QT-11 (waiting)", "Compare the story page with the list row"),
        expected="The list row names the waiting stage, e.g. Needs you: Develop.",
        actual="Story page names the stage; the list row shows only Needs you.",
    ),
    Bug(
        "SEDE-448", "Confluence Enterprise connector missing on devnext", Status.BLOCKED, area="Connectors",
        expected="A Confluence Enterprise option, with Jira Enterprise still working.",
        actual="Devnext lists only GitHub, Jira Cloud and Notion.",
    ),
    Bug(
        "SEDE-753", "GitHub Enterprise host and connector missing on devnext", Status.BLOCKED, area="Connectors",
        expected="A GitHub Enterprise host and connector for runs and repo connection.",
        actual="Devnext has github.com only.",
    ),
]

if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "docs" / "p1-bugs.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text(render_markdown(BUGS, heading="P1 bugs for Jira"), encoding="utf-8")
    print(f"wrote {out}")
