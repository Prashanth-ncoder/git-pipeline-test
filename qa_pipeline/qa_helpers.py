"""Small helpers used by the QA pipeline."""


def is_even(n: int) -> bool:
    """Return True if n is even; zero and negative evens count as even."""
    return n % 2 == 0
