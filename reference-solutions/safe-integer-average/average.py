import math


def safe_average(values):
    total = 0.0
    count = 0
    for value in values:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("values must be integers or floats")
        if isinstance(value, float) and not math.isfinite(value):
            raise ValueError("values must be finite")
        total += value
        count += 1
    if count == 0:
        raise ValueError("values must not be empty")
    return total / count
