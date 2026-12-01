from p1_tracker import Bug, Status, render_markdown


def test_summary_table_lists_every_bug():
    bugs = [
        Bug("SEDE-801", "Stage shown done", Status.FAIL, area="Pipeline"),
        Bug("SEDE-779", "No confirmation", Status.PARTLY),
    ]
    report = render_markdown(bugs)
    assert "| SEDE-801 | Fail | Pipeline | Stage shown done |" in report
    assert "| SEDE-779 | Partly reproduced | - | No confirmation |" in report


def test_steps_are_numbered_in_order():
    bug = Bug("SEDE-802", "Sub-tasks as Stories", Status.FAIL, steps=("Run QT-5", "Check Jira"))
    report = render_markdown([bug])
    assert "1. Run QT-5\n2. Check Jira" in report


def test_empty_fields_are_omitted():
    report = render_markdown([Bug("SEDE-798", "List row", Status.PARTLY)])
    assert "**Expected:**" not in report
    assert "**Evidence:**" not in report


def test_empty_input_still_renders_heading():
    report = render_markdown([], heading="Empty")
    assert report.startswith("# Empty")
    assert report.endswith("\n")
