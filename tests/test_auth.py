from starlette.requests import Request

from app.auth import is_authorized


def make_request(path: str, auth: str | None = None):
    headers = []
    if auth:
        headers.append((b"authorization", auth.encode()))
    scope = {
        "type": "http",
        "method": "POST",
        "path": path,
        "headers": headers,
        "client": ("127.0.0.1", 1234),
        "scheme": "http",
        "server": ("testserver", 80),
        "query_string": b"",
    }
    return Request(scope)


def test_health_is_open():
    request = make_request("/healthz")
    assert is_authorized(request) is True


def test_mcp_requires_auth():
    request = make_request("/mcp")
    assert is_authorized(request) is False


def test_mcp_accepts_bearer_token():
    request = make_request("/mcp", auth="Bearer dev-token-1")
    assert is_authorized(request) is True
