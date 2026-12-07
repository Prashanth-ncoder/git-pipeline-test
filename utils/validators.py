"""Input validation helpers for email addresses and Indian mobile numbers."""

import re

_PHONE_RE = re.compile(r"[6-9][0-9]{9}")


def is_valid_email(email):
    """Return True if email has one "@", a local part and a domain with a dot."""
    if not isinstance(email, str):
        return False
    email = email.strip()
    if email.count("@") != 1:
        return False
    local, domain = email.split("@")
    if not local or any(c.isspace() for c in email):
        return False
    if "." not in domain:
        return False
    return all(domain.split("."))


def is_valid_phone(phone):
    """Return True for a 10-digit Indian mobile number (optional +91 or 0)."""
    if not isinstance(phone, str):
        return False
    number = phone.replace(" ", "").replace("-", "")
    if number.startswith("+91"):
        number = number[3:]
    elif number.startswith("0"):
        number = number[1:]
    return _PHONE_RE.fullmatch(number) is not None


def validate_user(data):
    """Validate a dict with "email" and "phone"; return validity and errors."""
    if not isinstance(data, dict):
        data = {}
    errors = []
    if not is_valid_email(data.get("email")):
        errors.append("Invalid or missing email")
    if not is_valid_phone(data.get("phone")):
        errors.append("Invalid or missing phone")
    return {"valid": not errors, "errors": errors}
