import qa_pipeline


def test_module_docstring_is_one_line():
    doc = qa_pipeline.__doc__
    assert doc and doc.strip()
    assert "\n" not in doc.strip()


def test_public_api_unchanged():
    assert qa_pipeline.__all__ == ["record_stage", "load_records"]
