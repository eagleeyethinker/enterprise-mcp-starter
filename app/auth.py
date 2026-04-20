from starlette.requests import Request
from starlette.responses import JSONResponse

from app.config import get_settings


def is_authorized(request: Request) -> bool:
    settings = get_settings()
    if request.url.path in {"/healthz", "/docs", "/openapi.json"}:
        return True

    if not request.url.path.startswith("/mcp"):
        return True

    auth_header = request.headers.get("authorization", "")
    if not auth_header.lower().startswith("bearer "):
        return False

    token = auth_header.split(" ", 1)[1].strip()
    return token in settings.token_set


def unauthorized_response() -> JSONResponse:
    return JSONResponse(
        status_code=401,
        content={"error": "unauthorized", "message": "Valid bearer token required for MCP endpoint"},
    )
