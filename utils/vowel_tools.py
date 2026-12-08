"""Vowel helpers: count vowels and test for the presence of a vowel."""

# ASCII vowels only, both cases. str.lower() is not used: it maps some
# non-ASCII characters (for example U+0130) onto ASCII vowels.
VOWELS = frozenset("aeiouAEIOU")


def count_vowels(text: str) -> int:
    """Return the number of ASCII vowels (a, e, i, o, u) in text, case-insensitively."""
    return sum(1 for ch in text if ch in VOWELS)


def has_vowel(text: str) -> bool:
    """Return True if text contains at least one ASCII vowel, case-insensitively."""
    return any(ch in VOWELS for ch in text)
