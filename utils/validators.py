"""Email and phone validation helpers (standard library only)."""

import re

_EMAIL_RE = re.compile(
    r"^[A-Za-z0-9._%+-]+"
    r"@"
    r"[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?"
    r"(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?)*"
    r"\.[A-Za-z]{2,}\Z"
)

# Optional "+" country code, then digits grouped by spaces, dashes, dots or parentheses.
_PHONE_CHARS_RE = re.compile(r"^\+?[0-9 ().-]+\Z")


def is_valid_email(value):
    """Return True for a well-formed email address; False otherwise (never raises)."""
    if not isinstance(value, str) or not value or len(value) > 254:
        return False
    if ".." in value:
        return False
    local = value.partition("@")[0]
    if local.startswith(".") or local.endswith("."):
        return False
    return _EMAIL_RE.match(value) is not None


def is_valid_phone(value):
    """Return True for a formatted phone number; False otherwise (never raises).

    A number must have 7-15 digits and be formatted: a leading "+" or at least one
    separator (space, dash, dot or parentheses). Bare digits are rejected.
    """
    if not isinstance(value, str) or not value:
        return False
    value = value.strip()
    if not _PHONE_CHARS_RE.match(value):
        return False
    if "+" in value[1:]:
        return False
    if value.count("(") != value.count(")"):
        return False
    digits = [c for c in value if c in "0123456789"]
    if not 7 <= len(digits) <= 15:
        return False
    return value.startswith("+") or any(c in " ().-" for c in value)
