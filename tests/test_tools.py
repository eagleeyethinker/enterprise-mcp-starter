from app.tools import approve_refund, get_customer_balance, get_customer_profile, lookup_invoice


def test_get_customer_profile_success():
    result = get_customer_profile("1001")
    assert result["name"] == "Ava Johnson"


def test_get_customer_balance_success():
    result = get_customer_balance("1002")
    assert result["status"] == "past_due"


def test_lookup_invoice_success():
    result = lookup_invoice("INV-001")
    assert result["state"] == "open"


def test_approve_refund_policy_trigger():
    result = approve_refund("1001", 2500, "Large discretionary refund")
    assert result["approved"] is False
    assert result["requires_human_approval"] is True
