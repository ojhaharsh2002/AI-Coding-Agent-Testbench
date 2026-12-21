def _is_positive_int(value):
    return isinstance(value, int) and not isinstance(value, bool) and value > 0


def paginate(items, page, page_size):
    if not _is_positive_int(page):
        raise ValueError("page must be a positive integer")
    if not _is_positive_int(page_size):
        raise ValueError("page_size must be a positive integer")
    items = list(items)
    total_pages = -(-len(items) // page_size)
    start = (page - 1) * page_size
    return {
        "items": items[start:start + page_size],
        "page": page,
        "page_size": page_size,
        "total_pages": total_pages,
    }
