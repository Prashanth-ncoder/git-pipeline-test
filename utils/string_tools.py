import re

_NON_ALNUM = re.compile(r"[^a-z0-9]+")


def slugify(text: str) -> str:
    """Return a URL slug: lowercase, runs of non-alphanumerics become one hyphen, edges trimmed."""
    return _NON_ALNUM.sub("-", text.lower()).strip("-")
