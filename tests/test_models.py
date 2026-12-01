import pytest

from p1_tracker import Bug, Status, ValidationError


def make(**overrides):
    values = {"bug_id": "SEDE-801", "title": "Stage shown done with no checks", "status": Status.FAIL}
    values.update(overrides)
    return Bug(**values)


def test_valid_bug_is_accepted():
    bug = make()
    assert bug.bug_id == "SEDE-801"
    assert bug.status is Status.FAIL


def test_id_with_suffix_is_accepted():
    assert make(bug_id="SEDE-810 (extra)").bug_id == "SEDE-810 (extra)"


@pytest.mark.parametrize("bad_id", ["801", "sede-801", "SEDE-", "QT-24", ""])
def test_malformed_id_is_rejected(bad_id):
    with pytest.raises(ValidationError):
        make(bug_id=bad_id)


@pytest.mark.parametrize("blank_title", ["", "   "])
def test_blank_title_is_rejected(blank_title):
    with pytest.raises(ValidationError):
        make(title=blank_title)


def test_status_must_be_a_status_value():
    with pytest.raises(ValidationError):
        make(status="Fail")
