import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils.list_tools import chunk, dedupe


def test_chunk_splits_with_shorter_last_chunk():
    assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]


def test_chunk_empty_list_returns_empty_list():
    assert chunk([], 2) == []


def test_chunk_size_larger_than_list():
    assert chunk([1, 2], 10) == [[1, 2]]


@pytest.mark.parametrize("size", [0, -1, -5])
def test_chunk_rejects_non_positive_size(size):
    with pytest.raises(ValueError):
        chunk([1, 2, 3], size)


def test_chunk_large_input():
    result = chunk(list(range(10000)), 3)
    assert len(result) == 3334
    assert result[-1] == [9999]


def test_dedupe_keeps_first_occurrence_order():
    assert dedupe([3, 1, 3, 2, 1]) == [3, 1, 2]


def test_dedupe_empty_and_large_input():
    assert dedupe([]) == []
    assert dedupe([i % 100 for i in range(10000)]) == list(range(100))
