from mcp.server.fastmcp import FastMCP
import uvicorn

from app.config import get_settings
from app.tools import (
    approve_refund,
    get_customer_balance,
    get_customer_profile,
    list_open_incidents,
    lookup_invoice,
    open_support_case,
)

settings = get_settings()

mcp = FastMCP(
    settings.app_name,
    stateless_http=True,
    json_response=True,
)


@mcp.tool()
def get_customer_profile_tool(customer_id: str) -> dict:
    """Return a customer profile from the CRM domain."""
    return get_customer_profile(customer_id)


@mcp.tool()
def get_customer_balance_tool(customer_id: str) -> dict:
    """Return account balance information for a customer."""
    return get_customer_balance(customer_id)


@mcp.tool()
def open_support_case_tool(customer_id: str, issue: str, severity: str) -> dict:
    """Create a support case for a customer issue."""
    return open_support_case(customer_id, issue, severity)


@mcp.tool()
def approve_refund_tool(customer_id: str, amount: float, reason: str) -> dict:
    """Approve a refund when it fits policy limits; otherwise require human approval."""
    return approve_refund(customer_id, amount, reason)


@mcp.tool()
def lookup_invoice_tool(invoice_id: str) -> dict:
    """Lookup a billing invoice by invoice identifier."""
    return lookup_invoice(invoice_id)


@mcp.tool()
def list_open_incidents_tool(service_name: str) -> dict:
    """List simulated open incidents for a named service."""
    return list_open_incidents(service_name)


if __name__ == "__main__":
    uvicorn.run("server.asgi:app", host=settings.host, port=settings.port, reload=False)
