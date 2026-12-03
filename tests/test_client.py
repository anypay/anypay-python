import pytest

import anypayx
from anypayx import AnypayClient, AnypayConfig


def test_defaults_point_at_production() -> None:
    client = AnypayClient()
    assert client.config.base_url == "https://api.anypayx.com"
    assert client.config.access_token is None
    assert client.config.user_agent == f"anypay-python/{anypayx.__version__}"
    assert anypayx.__version__ == "0.0.0"


def test_accepts_token_and_base_url() -> None:
    client = AnypayClient("test-token", base_url="http://localhost:8000")
    assert client.config.access_token == "test-token"
    assert client.config.base_url == "http://localhost:8000"


def test_accepts_a_full_config() -> None:
    config = AnypayConfig(access_token="t", user_agent="my-app/1.0")
    assert AnypayClient(config=config).config is config


def test_config_is_immutable() -> None:
    config = AnypayConfig()
    with pytest.raises(AttributeError):
        config.access_token = "x"  # type: ignore[misc]


@pytest.mark.parametrize("render", [repr, str, lambda o: f"{o}", lambda o: f"{o!r}"])
def test_string_forms_redact_the_token(render: object) -> None:
    assert callable(render)
    client = AnypayClient("super-secret-token")
    for obj in (client, client.config):
        text = render(obj)
        assert "super-secret-token" not in text
        assert "<redacted>" in text
