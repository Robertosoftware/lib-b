import pytest

from lib_b import ConfigError, Field, load
from lib_b.loader import describe
from lib_b.parsing import parse_bool, parse_list

FIELDS = {
    "debug": Field(bool, default=False),
    "port": Field(int),
    "hosts": Field(list, default=[]),
    "token": Field(str, env="SERVICE_TOKEN", secret=True),
}


def test_load_with_prefix_and_env_override():
    env = {"APP_PORT": "8080", "APP_DEBUG": "Yes", "SERVICE_TOKEN": "s3cret", "APP_HOSTS": "a, ,b"}
    cfg = load(FIELDS, prefix="app", environ=env)
    assert (cfg.port, cfg.debug, cfg.hosts, cfg.token) == (8080, True, ["a", "b"], "s3cret")


def test_defaults_are_not_parsed():
    cfg = load({"n": Field(int, default="3")}, environ={})
    assert cfg.n == "3"


def test_all_problems_reported_at_once():
    with pytest.raises(ConfigError) as info:
        load(FIELDS, prefix="app", environ={"APP_DEBUG": "maybe"})
    assert info.value.problems == [
        "APP_DEBUG: not a boolean: 'maybe'",
        "APP_PORT is required",
        "SERVICE_TOKEN is required",
    ]


def test_describe_masks_secrets():
    cfg = load(FIELDS, environ={"PORT": "1", "SERVICE_TOKEN": "x"})
    assert describe(FIELDS, cfg)["token"] == "***"


def test_parsers():
    assert parse_bool("") is False
    assert parse_list("x;y", sep=";") == ["x", "y"]
    with pytest.raises(TypeError):
        Field(dict)
