import pytest

from utils.validators import is_valid_email, is_valid_phone, validate_user

# Made-up fixture data, assembled from parts.
AT = "@"
EMAIL = "user" + AT + "example.com"
PHONE = "98765" + "43210"
SPACED = "+91 " + "98765" + "-" + "43210"
BAD_PREFIXED = "+91 " + "12345" + " " + "67890"


@pytest.mark.parametrize("value", [EMAIL, "  " + EMAIL + "  ", "a" + AT + "b.co"])
def test_valid_emails(value):
    assert is_valid_email(value) is True


@pytest.mark.parametrize(
    "value",
    [
        "userexample.com",
        "user" + AT + AT + "example.com",
        AT + "example.com",
        "user" + AT + "example",
        "user" + AT + ".com",
        "user" + AT + "example.",
        "us er" + AT + "example.com",
        "",
        "   ",
        None,
        123,
        [EMAIL],
    ],
)
def test_invalid_emails(value):
    assert is_valid_email(value) is False


@pytest.mark.parametrize(
    "value",
    [PHONE, SPACED, "+91" + PHONE, "0" + PHONE, "98765 43210", "6000000000",
     " " + PHONE + " "],
)
def test_valid_phones(value):
    assert is_valid_phone(value) is True


@pytest.mark.parametrize(
    "value",
    ["1234567890", "98765", "5876543210", PHONE + "1", BAD_PREFIXED,
     "9876a43210", "91" + PHONE, "", None, 9876543210, "9" * 1000],
)
def test_invalid_phones(value):
    assert is_valid_phone(value) is False


def test_validate_user_ok():
    assert validate_user({"email": EMAIL, "phone": PHONE}) == {
        "valid": True,
        "errors": [],
    }


def test_validate_user_both_bad():
    result = validate_user({"email": "bad", "phone": "123"})
    assert result["valid"] is False
    assert len(result["errors"]) == 2


def test_validate_user_empty():
    result = validate_user({})
    assert result["valid"] is False
    assert len(result["errors"]) == 2


def test_validate_user_one_bad():
    result = validate_user({"email": EMAIL, "phone": "123"})
    assert result["valid"] is False
    assert len(result["errors"]) == 1


def test_validate_user_non_dict():
    assert validate_user(None)["valid"] is False
