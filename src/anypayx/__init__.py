"""Anypay for Python: the client for the Anypay API and its com.anypayx CloudEvents.

This is a pre-release skeleton. The full client (invoices, payment requests, accounts,
webhooks, events) will be generated from anypay-spec.
"""

from anypayx._client import DEFAULT_BASE_URL, AnypayClient, AnypayConfig
from anypayx._events import EVENT_TYPE_PREFIX, is_event_type
from anypayx._version import __version__

__all__ = [
    "DEFAULT_BASE_URL",
    "EVENT_TYPE_PREFIX",
    "AnypayClient",
    "AnypayConfig",
    "__version__",
    "is_event_type",
]
