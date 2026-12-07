"""Date helpers operating on YYYY-MM-DD strings (standard library only)."""

import re
from datetime import date

_FORMAT = re.compile(r"\d{4}-\d{2}-\d{2}")


def _parse(value):
    if not isinstance(value, str) or not _FORMAT.fullmatch(value):
        raise ValueError(f"expected a date in YYYY-MM-DD format, got {value!r}")
    return date.fromisoformat(value)


def days_between(start, end):
    """Return the signed number of days from start to end."""
    return (_parse(end) - _parse(start)).days


def is_weekend(value):
    """Return True when the date falls on a Saturday or Sunday."""
    return _parse(value).weekday() >= 5
