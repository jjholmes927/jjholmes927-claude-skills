from errors import BadRequest


def parse_id(raw):
    if not raw.isdigit() or int(raw) == 0:
        raise BadRequest(f"invalid id {raw!r}")
    return int(raw)
