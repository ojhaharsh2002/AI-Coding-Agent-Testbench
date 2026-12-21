def parse_flag(value):
    normalized = value.strip().lower()
    if normalized == "true":
        return True
    if normalized == "yes":
        return True
    if normalized == "1":
        return True
    if normalized == "false":
        return False
    if normalized == "no":
        return False
    if normalized == "0":
        return False
    raise ValueError("invalid flag")
