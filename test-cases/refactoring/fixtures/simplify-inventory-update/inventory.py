def update_inventory(stock, item, delta):
    if item in stock:
        if isinstance(delta, int) and not isinstance(delta, bool):
            updated = stock[item] + delta
            if updated >= 0:
                stock[item] = updated
                return True
            else:
                return False
        else:
            return False
    else:
        return False
