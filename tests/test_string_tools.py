import pytest

from utils.string_tools import slugify


def test_ac1_hello_world():
    assert slugify("Hello World!") == "hello-world"


def test_ac2_extra_spaces_trimmed_and_collapsed():
    assert slugify("  A  B  ") == "a-b"


def test_ac3_empty_string():
    assert slugify("") == ""


@pytest.mark.parametrize(
    "text,expected",
    [
        ("!!!", ""),
        ("a---b", "a-b"),
        ("Foo_Bar & Baz", "foo-bar-baz"),
    ],
)
def test_special_characters_and_repeated_hyphens(text, expected):
    assert slugify(text) == expected


def test_large_input_has_no_repeated_hyphens():
    result = slugify("word  !! " * 10000)
    assert "--" not in result
    assert not result.startswith("-") and not result.endswith("-")
