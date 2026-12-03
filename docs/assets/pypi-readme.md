# anypayx: Anypay for Python

The official Python client for the [Anypay](https://www.anypayx.com) API and its `com.anypayx` CloudEvents.

**Pre-release skeleton.** This version holds configuration and the CloudEvents type check only. The full client
(invoices, payment requests, accounts, webhooks, events) will be generated from
[anypay-spec](https://github.com/anypay/anypay-spec).

```python
from anypayx import AnypayClient, is_event_type

client = AnypayClient(access_token="...")
is_event_type("com.anypayx.invoice.paid.v1")  # True
```

Source, docs and status: <https://github.com/anypay/anypay-python>. MIT licensed.
