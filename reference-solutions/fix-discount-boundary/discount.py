import math


def price_after_discount(price, discount_percent):
    if not math.isfinite(price) or price < 0:
        raise ValueError("invalid price")
    if not math.isfinite(discount_percent) or not 0 <= discount_percent <= 100:
        raise ValueError("invalid discount")
    return round(price * (1 - discount_percent / 100), 2)
