"""Helpers for Anypay CloudEvents."""

import re

EVENT_TYPE_PREFIX = "com.anypayx."
"""The prefix of every Anypay CloudEvents ``type``."""

# Same pattern as anypay-spec's event linter, with the com.anypayx namespace.
_EVENT_TYPE = re.compile(r"com\.anypayx(\.[a-z][a-z0-9]*){2,}\.v[1-9][0-9]*")


def is_event_type(event_type: str) -> bool:
    """Report whether ``event_type`` is a well-formed Anypay CloudEvents type.

    The form is ``com.anypayx.<resource>.<action>.v<N>``, for example
    ``com.anypayx.invoice.paid.v1``.
    """
    return _EVENT_TYPE.fullmatch(event_type) is not None
