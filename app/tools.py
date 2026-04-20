from __future__ import annotations

from typing import Any

from app.config import get_settings
from app.models import RefundRequest, SupportCaseRequest
from app.utils import utc_now_iso

FAKE_CUSTOMERS = {
    "1001": {"customer_id": "1001", "name": "Ava Johnson", "segment": "gold", "status": "active"},
    "1002": {"customer_id": "1002", "name": "Raj Patel", "segment": "standard", "status": "active"},
    "1003": {"customer_id": "1003", "name": "Mia Chen", "segment": "platinum", "status": "delinquent"},
}

FAKE_BALANCES = {
    "1001": {"balance": 1250.75, "currency": "USD", "status": "current"},
    "1002": {"balance": 42.00, "currency": "USD", "status": "past_due"},
    "1003": {"balance": 0.00, "currency": "USD", "status": "current"},
}

FAKE_INVOICES = {
    "INV-001": {"invoice_id": "INV-001", "amount": 499.99, "currency": "USD", "state": "open"},
    "INV-002": {"invoice_id": "INV-002", "amount": 1299.00, "currency": "USD", "state": "paid"},
}

FAKE_INCIDENTS = {
    "payments": [
        {"incident_id": "INC-2001", "priority": "P2", "summary": "Increased payment retries"},
    ],
    "search": [
        {"incident_id": "INC-3100", "priority": "P3", "summary": "Indexer lag detected"},
    ],
}


def get_customer_profile(customer_id: str) -> dict[str, Any]:
    customer = FAKE_CUSTOMERS.get(customer_id)
    if not customer:
        return {"error": "not_found", "customer_id": customer_id}
    return customer


def get_customer_balance(customer_id: str) -> dict[str, Any]:
    balance = FAKE_BALANCES.get(customer_id)
    if not balance:
        return {"error": "not_found", "customer_id": customer_id}
    return {"customer_id": customer_id, **balance}


def open_support_case(customer_id: str, issue: str, severity: str) -> dict[str, Any]:
    payload = SupportCaseRequest(customer_id=customer_id, issue=issue, severity=severity)
    return {
        "case_id": f"CASE-{payload.customer_id}-{payload.severity.upper()}",
        "opened_at": utc_now_iso(),
        "status": "open",
        "customer_id": payload.customer_id,
        "issue": payload.issue,
        "severity": payload.severity,
    }


def approve_refund(customer_id: str, amount: float, reason: str) -> dict[str, Any]:
    settings = get_settings()
    payload = RefundRequest(customer_id=customer_id, amount=amount, reason=reason)

    if amount > settings.max_refund_amount:
        return {
            "approved": False,
            "reason": "Amount exceeds policy threshold",
            "requires_human_approval": True,
            "customer_id": payload.customer_id,
            "amount": payload.amount,
        }

    return {
        "approved": True,
        "refund_id": f"RFD-{payload.customer_id}-{int(payload.amount * 100)}",
        "processed_at": utc_now_iso(),
        "customer_id": payload.customer_id,
        "amount": payload.amount,
        "reason": payload.reason,
    }


def lookup_invoice(invoice_id: str) -> dict[str, Any]:
    invoice = FAKE_INVOICES.get(invoice_id)
    if not invoice:
        return {"error": "not_found", "invoice_id": invoice_id}
    return invoice


def list_open_incidents(service_name: str) -> dict[str, Any]:
    incidents = FAKE_INCIDENTS.get(service_name.lower(), [])
    return {"service_name": service_name, "count": len(incidents), "incidents": incidents}
