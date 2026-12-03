"""The Anypay API client (placeholder)."""

from dataclasses import dataclass, field

from anypayx._version import __version__

DEFAULT_BASE_URL = "https://api.anypayx.com"
"""The production API."""


@dataclass(frozen=True)
class AnypayConfig:
    """Settings for an :class:`AnypayClient`.

    ``repr`` and ``str`` are safe to log: the access token is redacted.
    """

    base_url: str = DEFAULT_BASE_URL
    access_token: str | None = field(default=None, repr=False)
    user_agent: str = f"anypay-python/{__version__}"

    def __repr__(self) -> str:
        """Return a loggable form with the access token redacted."""
        token = "None" if self.access_token is None else "<redacted>"
        return (
            f"AnypayConfig(base_url={self.base_url!r}, access_token={token}, "
            f"user_agent={self.user_agent!r})"
        )

    __str__ = __repr__


class AnypayClient:
    """The Anypay API client.

    This is a placeholder: it holds configuration only. Operations (invoices, payment
    requests, accounts, webhooks, events) will be generated from anypay-spec.
    """

    def __init__(
        self,
        access_token: str | None = None,
        *,
        base_url: str = DEFAULT_BASE_URL,
        config: AnypayConfig | None = None,
    ) -> None:
        """Create a client from an access token and base URL, or from a full config."""
        self.config = config or AnypayConfig(base_url=base_url, access_token=access_token)

    def __repr__(self) -> str:
        """Return a loggable form with the access token redacted."""
        return f"AnypayClient({self.config!r})"
