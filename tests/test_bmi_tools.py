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


@pytest.mark.parametrize("height", [0, -1.75])
def test_bmi_rejects_non_positive_height(height):
    with pytest.raises(ValueError):
        bmi(70, height)
