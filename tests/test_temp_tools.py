"""Tests for utils/temp_tools.py. Run from the repo root with `python -m pytest`."""

import pytest

from utils.temp_tools import c_to_f, f_to_c


def test_c_to_f_known_values():
    assert c_to_f(100) == pytest.approx(212.0)
    assert c_to_f(0) == pytest.approx(32.0)


def test_f_to_c_known_values():
    assert f_to_c(32) == pytest.approx(0.0)
    assert f_to_c(212) == pytest.approx(100.0)


@pytest.mark.parametrize("bad", ["abc", None, True, [1]])
def test_c_to_f_rejects_non_numbers(bad):
    with pytest.raises(TypeError):
        c_to_f(bad)


@pytest.mark.parametrize("bad", ["abc", None, False, (1,)])
def test_f_to_c_rejects_non_numbers(bad):
    with pytest.raises(TypeError):
        f_to_c(bad)
