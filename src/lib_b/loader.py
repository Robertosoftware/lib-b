from __future__ import annotations

import os
from collections.abc import Mapping
from types import SimpleNamespace

from lib_b.errors import ConfigError
from lib_b.fields import Field


def load(fields: Mapping[str, Field], *, prefix: str = "", environ: Mapping[str, str] | None = None) -> SimpleNamespace:
    """Read each field from environ (default os.environ) and return them as attributes.

    The variable for field `db_url` with prefix "APP" is APP_DB_URL; Field(env=...)
    overrides it and ignores the prefix. Collects every missing or unparsable
    value and raises one ConfigError listing them all.
    """
    environ = os.environ if environ is None else environ
    values: dict[str, object] = {}
    problems: list[str] = []
    for name, field in fields.items():
        var = field.env or "_".join(p for p in (prefix.upper(), name.upper()) if p)
        if var not in environ:
            if field.required:
                problems.append(f"{var} is required")
            else:
                values[name] = field.default
            continue
        try:
            values[name] = field.parse(environ[var])
        except ValueError as exc:
            problems.append(f"{var}: {exc}")
    if problems:
        raise ConfigError(problems)
    return SimpleNamespace(**values)


def describe(fields: Mapping[str, Field], settings: SimpleNamespace) -> dict[str, object]:
    """Settings as a dict for logging, with secret fields replaced by '***'."""
    return {name: "***" if f.secret else getattr(settings, name) for name, f in fields.items()}
