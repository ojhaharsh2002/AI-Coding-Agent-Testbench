def update_inventory(stock, item, delta):
    if item not in stock:
        return False
    if not isinstance(delta, int) or isinstance(delta, bool):
        return False
    updated = stock[item] + delta
    if updated < 0:
        return False
    stock[item] = updated
    return True
