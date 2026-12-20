def call_with_retries(operation, max_retries):
    attempts = 0
    while attempts <= max_retries:
        attempts += 1
        try:
            operation()
        except Exception:
            continue
        return None
    raise RuntimeError("operation failed")
