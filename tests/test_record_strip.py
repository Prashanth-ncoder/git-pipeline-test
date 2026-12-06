from qa_pipeline import record_stage


def test_stage_name_is_stripped(tmp_path):
    record = record_stage(
        tmp_path / "records.json", "  Develop  ", "coder", "pytest", "haiku"
    )
    assert record["stage"] == "Develop"
