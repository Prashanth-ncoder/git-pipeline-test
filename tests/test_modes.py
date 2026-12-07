import pytest

from qa_pipeline import permission_for


@pytest.mark.parametrize("action", ["push", "deploy", "", "x" * 1000])
def test_full_allows_everything(action):
    assert permission_for("full", action) == "allow"
    assert permission_for("full", action, ["push"]) == "allow"


@pytest.mark.parametrize("action", ["push", "deploy", "", "x" * 1000])
def test_approve_each_asks_for_everything(action):
    assert permission_for("approve_each", action) == "ask"


def test_custom_asks_only_for_listed_actions():
    listed = ["push", "deploy"]
    assert permission_for("custom", "push", listed) == "ask"
    assert permission_for("custom", "deploy", listed) == "ask"
    assert permission_for("custom", "test", listed) == "allow"


def test_custom_without_list_allows():
    assert permission_for("custom", "push") == "allow"
    assert permission_for("custom", "push", None) == "allow"


def test_custom_large_list():
    listed = [f"a{i}" for i in range(10000)]
    assert permission_for("custom", "a9999", listed) == "ask"
    assert permission_for("custom", "b", listed) == "allow"


@pytest.mark.parametrize("mode", ["nope", "", "FULL", None, "Custom"])
def test_unknown_mode_raises(mode):
    with pytest.raises(ValueError, match="unknown mode"):
        permission_for(mode, "push")


def test_unknown_mode_raises_with_list():
    with pytest.raises(ValueError):
        permission_for("bad", "push", [])
