import re


def slugify(text):
    """Lowercase text, replace runs of non-alphanumerics with one hyphen."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
