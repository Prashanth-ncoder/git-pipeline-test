from qa_pipeline import build_report, record_stage, report_file


def rec(stage, model="haiku", **kw):
    r = {"stage": stage, "agent": "a", "skill": "s", "model": model}
    r.update(kw)
    return r


def test_lines_in_order_with_all_fields():
    lines = build_report([rec("Design", "sonnet"), rec("Test")]).splitlines()
    assert lines[0].startswith("1. Design")
    assert (
        "agent=a" in lines[0] and "skill=s" in lines[0] and "model=sonnet" in lines[0]
    )
    assert lines[1].startswith("2. Test")


def test_summary_counts_per_model():
    text = build_report([rec("A", "sonnet"), rec("B"), rec("C")])
    assert "Total stages: 3" in text
    assert "haiku: 2" in text and "sonnet: 1" in text


def test_empty_list():
    assert build_report([]) == "No stages recorded."


def test_missing_file(tmp_path):
    assert report_file(tmp_path / "none.json") == "No stages recorded."


def test_missing_field_shows_dash():
    text = build_report([{"stage": "X"}])
    assert "agent=-" in text and "model=-" in text


def test_volume_1000_records():
    text = build_report([rec(f"S{i}") for i in range(1000)])
    stage_lines = [ln for ln in text.splitlines() if ln[:1].isdigit()]
    assert len(stage_lines) == 1000
    assert "Total stages: 1000" in text


def test_report_file_reads_saved_records(tmp_path):
    path = tmp_path / "r.json"
    record_stage(path, "Develop", "coder", "py", "haiku")
    assert "1. Develop" in report_file(path)
