"""Reusable input validators for email addresses and Indian mobile numbers."""

import re
from typing import Any

# 10 digits, first digit 6-9 (Indian mobile numbers), after prefix removal.
_PHONE_RE = re.compile(r"[6-9][0-9]{9}")


def is_valid_email(email: Any) -> bool:
    """Return True if ``email`` is a plausible email address.

    The address must contain exactly one "@", at least one character before
    it, and a domain with a "." that has non-empty labels. Surrounding spaces
    are ignored; inner whitespace is not allowed. Never raises.
    """
    if not isinstance(email, str):
        return False
    value = email.strip()
    if not value or re.search(r"\s", value) or value.count("@") != 1:
        return False
    local, domain = value.split("@")
    if not local or "." not in domain:
        return False
    return all(domain.split("."))


def is_valid_phone(phone: Any) -> bool:
    """Return True if ``phone`` is a valid 10-digit Indian mobile number.

    The number must start with 6, 7, 8 or 9. An optional "+91" or "0" prefix
    is allowed; spaces and hyphens are ignored. Never raises.
    """
    if not isinstance(phone, str):
        return False
    value = re.sub(r"[ \-]", "", phone)
    if value.startswith("+91"):
        value = value[3:]
    elif value.startswith("0"):
        value = value[1:]
    return _PHONE_RE.fullmatch(value) is not None


def validate_user(data: dict[str, Any]) -> dict[str, Any]:
    """Validate the "email" and "phone" entries of ``data``.

    Returns {"valid": True, "errors": []} when both are valid, otherwise
    {"valid": False, "errors": [...]} with one message per invalid or
    missing field.
    """
    source = data if isinstance(data, dict) else {}
    errors = []
    if not is_valid_email(source.get("email")):
        errors.append("Invalid or missing email address.")
    if not is_valid_phone(source.get("phone")):
        errors.append("Invalid or missing phone number.")
    return {"valid": not errors, "errors": errors}
