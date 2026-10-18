from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from lib_b.parsing import PARSERS

_MISSING = object()


@dataclass(frozen=True)
class Field:
    """One setting. `type` is one of bool, int, float, str, list.

    With no default the field is required. A default is returned as given,
    not parsed, so Field(int, default="3") yields the string "3".
    """

    type: type = str
    default: Any = _MISSING
    env: str | None = None  # overrides the derived PREFIX_NAME variable
    secret: bool = False  # masked in describe()

    def __post_init__(self) -> None:
        if self.type not in PARSERS:
            raise TypeError(f"unsupported field type: {self.type!r}")

    @property
    def required(self) -> bool:
        return self.default is _MISSING

    def parse(self, raw: str) -> Any:
        return PARSERS[self.type](raw)
