import json
from qa_pipeline import record_stage


def test_stage_name_is_stripped(tmp_path):
    record = record_stage(
        tmp_path / "records.json", "  Develop  ", "coder", "pytest", "haiku"
    )
    assert record["stage"] == "Develop"


def test_stripped_stage_is_saved_to_file(tmp_path):
    path = tmp_path / "records.json"
    record = record_stage(path, "  Develop  ", "coder", "pytest", "haiku")
    assert record["stage"] == "Develop"
    saved = json.loads(path.read_text())
    assert saved[0]["stage"] == "Develop"
