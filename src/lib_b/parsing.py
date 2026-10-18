from __future__ import annotations

_TRUE = {"1", "true", "yes", "on"}
_FALSE = {"0", "false", "no", "off", ""}


def parse_bool(raw: str) -> bool:
    """Case-insensitive; an empty string is False rather than an error."""
    value = raw.strip().lower()
    if value in _TRUE:
        return True
    if value in _FALSE:
        return False
    raise ValueError(f"not a boolean: {raw!r}")


def parse_list(raw: str, sep: str = ",") -> list[str]:
    """Split on sep, strip items, and drop empty ones: 'a, ,b' -> ['a', 'b']."""
    return [item.strip() for item in raw.split(sep) if item.strip()]


PARSERS = {bool: parse_bool, int: int, float: float, str: str, list: parse_list}
