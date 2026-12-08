import pytest

from utils.vowel_tools import count_vowels, has_vowel


@pytest.mark.parametrize(
    "text, expected",
    [("Hello World", 3), ("", 0)],
    ids=["hello-world", "empty"],
)
def test_count_vowels_examples(text, expected):
    assert count_vowels(text) == expected


def test_count_vowels_is_case_insensitive():
    assert count_vowels("AEIOU") == 5
    assert count_vowels("aEiOu") == 5


@pytest.mark.parametrize(
    "text, expected",
    [("rhythm", False), ("apple", True), ("", False)],
    ids=["rhythm-no-vowel", "apple-has-vowel", "empty"],
)
def test_has_vowel_examples(text, expected):
    assert has_vowel(text) is expected


@pytest.mark.parametrize(
    "text",
    ["İ", "é", "ÉTÉ", "y", "Y"],
    ids=["dotted-capital-i", "e-acute", "e-acute-upper", "y-lower", "y-upper"],
)
def test_non_ascii_and_y_are_not_vowels(text):
    assert count_vowels(text) == 0
    assert has_vowel(text) is False
