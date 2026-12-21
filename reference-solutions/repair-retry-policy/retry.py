def call_with_retries(operation, max_retries):
    if not isinstance(max_retries, int) or isinstance(max_retries, bool) or max_retries < 0:
        raise ValueError("max_retries must be a non-negative integer")
    for attempt in range(max_retries + 1):
        try:
            return operation()
        except TimeoutError:
            if attempt == max_retries:
                raise
