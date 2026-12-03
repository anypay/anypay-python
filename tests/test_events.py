import pytest

from anypayx import EVENT_TYPE_PREFIX, is_event_type


@pytest.mark.parametrize(
    "event_type",
    [
        "com.anypayx.invoice.paid.v1",
        "com.anypayx.invoice.created.v1",
        "com.anypayx.payment.confirmed.v12",
        "com.anypayx.invoice.payment2.received.v1",
    ],
)
def test_accepts_well_formed_types(event_type: str) -> None:
    assert is_event_type(event_type)
    assert event_type.startswith(EVENT_TYPE_PREFIX)


@pytest.mark.parametrize(
    "event_type",
    [
        "",
        "com.anypay.invoice.paid.v1",
        "anypay.invoice.paid.v1",
        "com.anypayx.invoice.v1",
        "com.anypayx.invoice.paid",
        "com.anypayx.invoice.paid.v0",
        "com.anypayx.invoice.paid.v01",
        "com.anypayx.Invoice.paid.v1",
        "com.anypayx.invoice_x.paid.v1",
        "com.anypayx.invoice..paid.v1",
        "com.anypayx.1invoice.paid.v1",
        "com.anypayx.invoice.paid.v1.",
        "com.anypayx.invoice.paid.vx",
        "com.anypayx.invoice.paid.v1\n",
    ],
)
def test_rejects_malformed_types(event_type: str) -> None:
    assert not is_event_type(event_type)
