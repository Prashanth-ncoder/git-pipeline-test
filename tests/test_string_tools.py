import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils.string_tools import slugify, truncate  # noqa: E402


def test_slugify_basic():
    assert slugify("Hello World!") == "hello-world"


def test_slugify_empty():
    assert slugify("") == ""


def test_slugify_collapses_and_strips_separators():
    assert slugify("  A -- b__c  ") == "a-b-c"


def test_truncate_long_text():
    assert truncate("hello world", 5) == "hello..."


def test_truncate_short_text_unchanged():
    assert truncate("hi", 5) == "hi"


def test_truncate_exact_length_unchanged():
    assert truncate("hello", 5) == "hello"


def test_truncate_negative_length_raises():
    with pytest.raises(ValueError):
        truncate("hello", -1)
