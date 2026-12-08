import pytest

from utils.bmi_tools import bmi, bmi_category


def test_bmi_rounds_to_two_decimals():
    assert bmi(70, 1.75) == 22.86


@pytest.mark.parametrize(
    "value,expected",
    [(17, "underweight"), (22, "normal"), (27, "overweight"), (32, "obese")],
    ids=["underweight", "normal", "overweight", "obese"],
)
def test_bmi_category(value, expected):
    assert bmi_category(value) == expected


@pytest.mark.parametrize("height", [0, -1.75, float("nan"), float("inf")])
def test_bmi_rejects_invalid_height(height):
    with pytest.raises(ValueError):
        bmi(70, height)


def test_bmi_category_rejects_nan():
    with pytest.raises(ValueError):
        bmi_category(float("nan"))


@pytest.mark.parametrize(
    "value,expected",
    [
        (18.49, "underweight"),
        (18.5, "normal"),
        (24.99, "normal"),
        (25, "overweight"),
        (29.99, "overweight"),
        (30, "obese"),
    ],
    ids=["below-18.5", "at-18.5", "below-25", "at-25", "below-30", "at-30"],
)
def test_bmi_category_boundaries(value, expected):
    assert bmi_category(value) == expected
