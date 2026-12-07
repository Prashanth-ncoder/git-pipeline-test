"""Small string helpers using only the standard library."""

import re

_NON_ALNUM = re.compile(r"[^a-z0-9]+")


def slugify(text: str) -> str:
    """Return a lowercase, hyphen-separated slug of ``text``."""
    return _NON_ALNUM.sub("-", text.lower()).strip("-")


def truncate(text: str, length: int) -> str:
    """Cut ``text`` to ``length`` characters and append "..." if it was longer."""
    if length < 0:
        raise ValueError("length must be non-negative")
    if len(text) <= length:
        return text
    return text[:length] + "..."
