import math


def _is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


def _is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def summarize_sales(rows):
    summary = {}
    for row in rows:
        try:
            product, quantity, price = row["product"], row["quantity"], row["unit_price"]
        except (KeyError, TypeError):
            continue
        if not (isinstance(product, str) and product):
            continue
        if not _is_int(quantity) or quantity < 0:
            continue
        if not _is_number(price) or price < 0:
            continue
        entry = summary.setdefault(product, {"total_quantity": 0, "total_revenue": 0})
        entry["total_quantity"] += quantity
        entry["total_revenue"] += quantity * price
    return summary
