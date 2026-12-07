import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils.date_tools import days_between, is_weekend


def test_days_between_example():
    assert days_between("2026-01-01", "2026-01-31") == 30


def test_days_between_same_day_and_negative():
    assert days_between("2026-01-01", "2026-01-01") == 0
    assert days_between("2026-01-31", "2026-01-01") == -30


def test_days_between_leap_year_boundary():
    assert days_between("2024-02-28", "2024-03-01") == 2
    assert days_between("2000-01-01", "2026-01-01") == 9497


def test_is_weekend_sunday_true():
    assert is_weekend("2026-12-06") is True


def test_is_weekend_monday_false():
    assert is_weekend("2026-12-07") is False


def test_is_weekend_saturday_true_friday_false():
    assert is_weekend("2026-12-05") is True
    assert is_weekend("2026-12-04") is False


@pytest.mark.parametrize(
    "bad",
    [
        "",
        "2026/01/01",
        "01-01-2026",
        "2026-1-1",
        "2026-13-01",
        "2026-02-30",
        "not a date",
        "2026-01-01T00:00",
        None,
        20260101,
    ],
)
def test_invalid_format_raises_value_error(bad):
    with pytest.raises(ValueError):
        is_weekend(bad)
    with pytest.raises(ValueError):
        days_between(bad, "2026-01-01")
    with pytest.raises(ValueError):
        days_between("2026-01-01", bad)
