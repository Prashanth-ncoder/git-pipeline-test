import pytest

from utils.distance_tools import km_to_miles, miles_to_km


def test_km_to_miles_returns_6_21_for_10_km():
    assert km_to_miles(10) == 6.21


def test_miles_to_km_returns_16_09_for_10_miles():
    assert miles_to_km(10) == 16.09


@pytest.mark.parametrize("func", [km_to_miles, miles_to_km])
def test_negative_distance_raises_value_error(func):
    with pytest.raises(ValueError):
        func(-1)


@pytest.mark.parametrize("func", [km_to_miles, miles_to_km])
def test_zero_distance_returns_zero(func):
    assert func(0) == 0.0


@pytest.mark.parametrize("func", [km_to_miles, miles_to_km])
@pytest.mark.parametrize("value", [float("nan"), float("inf")], ids=["nan", "inf"])
def test_non_finite_distance_raises_value_error(func, value):
    with pytest.raises(ValueError):
        func(value)
