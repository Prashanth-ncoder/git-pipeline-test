"""QT-26 acceptance tests: calc helpers reject non-numeric and non-finite input."""

import sys

import pytest

from calc import average, discount

BAD_VALUES = [
    "5",
    "",
    "0",
    None,
    True,
    False,
    {},
    [1],
    float("nan"),
    float("inf"),
    float("-inf"),
]


def _message(exc_info):
    return str(exc_info.value)


# Criterion 1, 2, 3, 4: every bad element is rejected with a named TypeError.
@pytest.mark.parametrize("bad", BAD_VALUES)
def test_average_rejects_bad_element_with_named_type_error(bad):
    with pytest.raises(TypeError) as exc_info:
        average([1, bad])
    assert _message(exc_info).startswith(
        "average: values element must be a finite number"
    )


@pytest.mark.parametrize("bad", BAD_VALUES)
def test_discount_rejects_bad_price_with_named_type_error(bad):
    with pytest.raises(TypeError) as exc_info:
        discount(bad, 10)
    assert _message(exc_info).startswith("discount: price must be a finite number")


@pytest.mark.parametrize("bad", BAD_VALUES)
def test_discount_rejects_bad_percent_with_named_type_error(bad):
    with pytest.raises(TypeError) as exc_info:
        discount(100, bad)
    assert _message(exc_info).startswith("discount: percent must be a finite number")


# Criterion 3, 4: a non-list values argument is rejected by name, including the
# empty string, which must not be silently averaged to 0.
@pytest.mark.parametrize("bad", [None, 5, "", "5", {}])
def test_average_rejects_non_list_argument_with_named_type_error(bad):
    with pytest.raises(TypeError) as exc_info:
        average(bad)
    assert _message(exc_info).startswith("average: values must be a list or tuple")


def test_average_rejects_string_argument_not_coerced_to_zero():
    with pytest.raises(TypeError):
        average("")


# Criterion 5, 6: finite values are accepted and results unchanged.
def test_average_accepts_max_and_min_float_values():
    assert average([sys.float_info.max, 0]) == sys.float_info.max / 2
    assert average([sys.float_info.min, 0]) == sys.float_info.min / 2


def test_average_accepts_negative_max_and_zero():
    assert average([-sys.float_info.max, 0]) == -sys.float_info.max / 2
    assert average([0]) == 0


def test_discount_accepts_boundary_finite_values_unchanged():
    assert discount(0, 50) == 0
    assert discount(100, 10) == 90
    assert discount(-sys.float_info.max, 0) == -sys.float_info.max


def test_average_existing_results_unchanged():
    assert average([2, 4]) == 3
    assert average([]) == 0
    assert average((2, 4)) == 3


# Criterion 7: volume. 1,000 valid calls are all accepted with no added error.
def test_volume_one_thousand_valid_calls_accepted():
    for i in range(1000):
        assert average([i, i + 2]) == i + 1
        assert discount(i, 10) == pytest.approx(i * 0.9)


def test_volume_large_valid_list_accepted():
    values = list(range(100_000))
    assert average(values) == 49999.5


def test_volume_bad_element_late_in_large_list_rejected():
    values = list(range(100_000)) + ["x"]
    with pytest.raises(
        TypeError, match="^average: values element must be a finite number"
    ):
        average(values)
