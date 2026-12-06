import pytest

from qa_pipeline.record import load_records, record_stage


def test_blank_file_is_empty(tmp_path):
    p = tmp_path / "r.json"
    p.write_text("  \n")
    assert load_records(p) == []


def test_invalid_json_raises_value_error(tmp_path):
    p = tmp_path / "r.json"
    p.write_text("{oops")
    with pytest.raises(ValueError, match="valid JSON"):
        load_records(p)


def test_non_list_json_raises_value_error(tmp_path):
    p = tmp_path / "r.json"
    p.write_text('{"a": 1}')
    with pytest.raises(ValueError, match="list"):
        record_stage(p, "s", "a", "k", "m")


def test_missing_parent_dir_is_created(tmp_path):
    p = tmp_path / "sub" / "r.json"
    record_stage(p, "s", "a", "k", "m")
    assert len(load_records(p)) == 1
