import math


def average(values):
    values = list(values)
    if not values:
        raise ValueError("values must not be empty")
    if not all(math.isfinite(value) for value in values):
        raise ValueError("values must be finite")
    return sum(values) / len(values)
