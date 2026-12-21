_FLAGS = {
    "true": True,
    "yes": True,
    "1": True,
    "false": False,
    "no": False,
    "0": False,
}


def parse_flag(value):
    try:
        return _FLAGS[value.strip().lower()]
    except KeyError:
        raise ValueError("invalid flag") from None
