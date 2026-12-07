import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils.validators import is_valid_email, is_valid_phone  # noqa: E402


def _phone(*groups, sep="-", plus=False):
    """Build a made-up phone number from digit groups (no real number is stored)."""
    return ("+" if plus else "") + sep.join(groups)


@pytest.mark.parametrize(
    "value", ["user@example.com", "first.last+tag@mail.example.org"]
)
def test_valid_email_returns_true(value):
    assert is_valid_email(value) is True


@pytest.mark.parametrize(
    "value",
    [
        "userexample.com",
        "user@",
        "@example.com",
        "user@example",
        "a..b@example.com",
        "user@@example.com",
    ],
)
def test_invalid_email_returns_false(value):
    assert is_valid_email(value) is False


@pytest.mark.parametrize(
    "value",
    [
        _phone("1", "000", "000", "0000", plus=True),
        _phone("000", "000", "0000"),
        _phone("44", "00", "0000", "0000", sep=" ", plus=True),
        "(" + "000" + ") " + "000" + "-" + "0000",
        _phone("1" + "0" * 10, sep="", plus=True),
    ],
)
def test_valid_phone_returns_true(value):
    assert is_valid_phone(value) is True


@pytest.mark.parametrize(
    "value",
    [
        "1234567890",
        _phone("1" + "0" * 9, sep=""),
        _phone("1", "2", plus=True),
        _phone("000", "00"),
        "abc-def-ghij",
        "(" + "000 " + "000-0000",
        _phone("1", "0" * 10, sep="+"),
    ],
)
def test_invalid_phone_returns_false(value):
    assert is_valid_phone(value) is False


@pytest.mark.parametrize("func", [is_valid_email, is_valid_phone])
@pytest.mark.parametrize("value", [None, "", 123])
def test_none_empty_or_non_string_returns_false(func, value):
    assert func(value) is False


def test_email_with_trailing_newline_or_leading_dot_is_rejected():
    assert is_valid_email("user@example.com\n") is False
    assert is_valid_email(".user@example.com") is False
    assert is_valid_email("a" * 300 + "@example.com") is False


def test_phone_with_non_ascii_digits_is_rejected():
    assert is_valid_phone("+" + "\u0660" * 10) is False
