from qa_pipeline.record import record_stage
from qa_pipeline.summary import summarize_stages


def test_counts_total_and_stages(tmp_path):
    path = tmp_path / "r.json"
    record_stage(path, "elaborate", "a", "s", "m1")
    record_stage(path, "develop", "a", "s", "m1")
    record_stage(path, "develop", "a", "s", "m1")
    result = summarize_stages(path)
    assert result["total"] == 3
    assert result["by_stage"] == {"elaborate": 1, "develop": 2}


def test_models_unique_and_sorted(tmp_path):
    path = tmp_path / "r.json"
    for model in ["zeta", "alpha", "zeta", "mid"]:
        record_stage(path, "develop", "a", "s", model)
    assert summarize_stages(path)["models"] == ["alpha", "mid", "zeta"]


def test_missing_file_returns_empty_summary(tmp_path):
    assert summarize_stages(tmp_path / "none.json") == {
        "total": 0,
        "by_stage": {},
        "models": [],
    }


def test_none_model_is_counted_but_not_listed(tmp_path):
    path = tmp_path / "r.json"
    record_stage(path, "develop", "a", "s", None)
    record_stage(path, "review", "a", "s", "m1")
    result = summarize_stages(path)
    assert result["total"] == 2
    assert result["by_stage"] == {"develop": 1, "review": 1}
    assert result["models"] == ["m1"]


def test_record_without_model_key_is_counted_but_not_listed(tmp_path):
    path = tmp_path / "r.json"
    path.write_text('[{"stage": "develop"}, {"stage": "develop", "model": "m1"}]')
    result = summarize_stages(path)
    assert result["total"] == 2
    assert result["by_stage"] == {"develop": 2}
    assert result["models"] == ["m1"]
