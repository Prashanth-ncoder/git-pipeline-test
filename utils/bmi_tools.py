"""Body mass index (BMI) helpers using only the standard library."""

import math


def bmi(weight_kg, height_m):
    """Return the BMI for a weight in kilograms and a height in metres, rounded to 2 decimals.

    Raises ValueError if height_m is 0 or negative, NaN or infinite.
    """
    if not height_m > 0 or math.isinf(height_m):
        raise ValueError("height must be a finite number greater than 0")
    return round(weight_kg / (height_m**2), 2)


def bmi_category(bmi_value):
    """Return the WHO adult category name for a BMI value.

    Below 18.5 is "underweight", below 25 is "normal", below 30 is "overweight",
    and 30 or above is "obese". Raises ValueError for NaN.
    """
    if math.isnan(bmi_value):
        raise ValueError("bmi value must be a number, not NaN")
    if bmi_value < 18.5:
        return "underweight"
    if bmi_value < 25:
        return "normal"
    if bmi_value < 30:
        return "overweight"
    return "obese"
