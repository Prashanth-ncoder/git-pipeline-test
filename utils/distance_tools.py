"""Convert distances between kilometres and miles using the standard library only."""

import math

KM_TO_MILES_FACTOR = 0.621371
MILES_TO_KM_FACTOR = 1.609344


def _check_distance(distance):
    """Raise ValueError if distance is negative, NaN or infinite."""
    if not math.isfinite(distance):
        raise ValueError("distance must be a finite number")
    if distance < 0:
        raise ValueError("distance must not be negative")


def km_to_miles(km):
    """Return the distance in miles for km kilometres, rounded to 2 decimals.

    Raises ValueError if km is negative, NaN or infinite.
    """
    _check_distance(km)
    return round(km * KM_TO_MILES_FACTOR, 2)


def miles_to_km(miles):
    """Return the distance in kilometres for miles miles, rounded to 2 decimals.

    Raises ValueError if miles is negative, NaN or infinite.
    """
    _check_distance(miles)
    return round(miles * MILES_TO_KM_FACTOR, 2)
