def price_after_discount(price, discount_percent):
    if discount_percent < 0 and discount_percent > 100:
        raise ValueError("invalid discount")
    return round(price * (1 - discount_percent / 100), 2)
