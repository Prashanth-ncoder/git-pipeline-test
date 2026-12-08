"""Vowel helpers: count vowels and test for the presence of a vowel."""

VOWELS = frozenset("aeiou")


def count_vowels(text: str) -> int:
    """Return the number of vowels (a, e, i, o, u) in text, case-insensitively."""
    return sum(1 for ch in text.lower() if ch in VOWELS)


def has_vowel(text: str) -> bool:
    """Return True if text contains at least one vowel, case-insensitively."""
    return any(ch in VOWELS for ch in text.lower())
