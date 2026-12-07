import pytest

from qa_pipeline import mark_interrupted, resume_run


@pytest.mark.parametrize("status", ["running", "interrupted", "done", None])
def test_mark_interrupted_sets_status(status):
    state = {"status": status}
    mark_interrupted(state)
    assert state["status"] == "interrupted"


@pytest.mark.parametrize("confirmed", [False, None, 0, "", "yes", 1])
def test_resume_without_true_raises_and_keeps_status(confirmed):
    state = {"status": "interrupted"}
    with pytest.raises(ValueError):
        resume_run(state, confirmed)
    assert state["status"] == "interrupted"


def test_resume_confirmed_false_keyword_keeps_status():
    state = {"status": "interrupted"}
    with pytest.raises(ValueError):
        resume_run(state, confirmed=False)
    assert state == {"status": "interrupted"}


def test_resume_confirmed_sets_running():
    state = {"status": "interrupted"}
    resume_run(state, confirmed=True)
    assert state["status"] == "running"


def test_interrupt_then_resume_round_trip():
    state = {"status": "running", "stage": "Develop"}
    mark_interrupted(state)
    resume_run(state, True)
    assert state == {"status": "running", "stage": "Develop"}
