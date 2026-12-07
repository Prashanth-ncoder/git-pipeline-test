import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils.validators import is_valid_email, is_valid_phone, validate_user


def mail(local, domain):
    return local + "@" + domain


GOOD_EMAIL = mail("user", "example.invalid")
GOOD_PHONE = "98" + "76543210"


@pytest.mark.parametrize(
    "value", [GOOD_EMAIL, "  " + GOOD_EMAIL + "  ", mail("a", "b.co")]
)
def test_valid_emails(value):
    assert is_valid_email(value) is True


@pytest.mark.parametrize(
    "value",
    [
        "userexample.com",
        mail("a", "@b.com"),
        mail("", "example.com"),
        mail("user", "example"),
        mail("user", ".com"),
        mail("user", "example."),
        mail("us er", "example.com"),
        "",
        "   ",
        None,
        123,
        [GOOD_EMAIL],
    ],
)
def test_invalid_emails(value):
    assert is_valid_email(value) is False


@pytest.mark.parametrize(
    "value",
    [
        GOOD_PHONE,
        "+91 " + GOOD_PHONE[:5] + "-" + GOOD_PHONE[5:],
        "0" + GOOD_PHONE,
        "6000000000",
        "98 76 54 32 10",
    ],
)
def test_valid_phones(value):
    assert is_valid_phone(value) is True


@pytest.mark.parametrize(
    "value",
    [
        "1234567890",
        "5876543210",
        "987654321",
        "98765432101",
        "+919876",
        "abcdefghij",
        "",
        None,
        9876543210,
        "+91+91" + GOOD_PHONE,
    ],
)
def test_invalid_phones(value):
    assert is_valid_phone(value) is False


def test_validate_user_ok():
    data = {"email": GOOD_EMAIL, "phone": GOOD_PHONE}
    assert validate_user(data) == {"valid": True, "errors": []}


def test_validate_user_both_bad():
    result = validate_user({"email": "bad", "phone": "123"})
    assert result["valid"] is False
    assert len(result["errors"]) == 2


def test_validate_user_missing_and_non_dict():
    assert len(validate_user({})["errors"]) == 2
    assert len(validate_user({"email": GOOD_EMAIL})["errors"]) == 1
    assert validate_user(None)["valid"] is False


def test_volume_many_inputs():
    for i in range(5000):
        assert is_valid_email(mail(f"user{i}", "example.invalid"))
        assert is_valid_phone("9" + f"{i:09d}")
