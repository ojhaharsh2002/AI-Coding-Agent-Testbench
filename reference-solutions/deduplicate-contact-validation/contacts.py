def _clean_contact(value, is_valid):
    if not isinstance(value, str):
        raise TypeError("contact must be text")
    cleaned = value.strip()
    if not cleaned or not is_valid(cleaned):
        raise ValueError("invalid contact")
    return cleaned


def validate_email(value):
    return _clean_contact(value, lambda text: "@" in text)


def validate_phone(value):
    return _clean_contact(value, lambda text: any(char.isdigit() for char in text))
