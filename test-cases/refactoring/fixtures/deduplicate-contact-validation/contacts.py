def validate_email(value):
    if not isinstance(value, str):
        raise TypeError("contact must be text")
    cleaned = value.strip()
    if not cleaned or "@" not in cleaned:
        raise ValueError("invalid contact")
    return cleaned


def validate_phone(value):
    if not isinstance(value, str):
        raise TypeError("contact must be text")
    cleaned = value.strip()
    if not cleaned or not any(char.isdigit() for char in cleaned):
        raise ValueError("invalid contact")
    return cleaned
