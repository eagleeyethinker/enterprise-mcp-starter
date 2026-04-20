from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from starlette.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.logging_config import configure_logging
from app.middleware import AuthMiddleware, RateLimitMiddleware, RequestSizeMiddleware
from server.mcp_http_server import mcp

settings = get_settings()
configure_logging(settings.log_level)

# Initialize session manager before lifespan runs (streamable_http_path defaults to "/mcp")
_mcp_app = mcp.streamable_http_app()


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with mcp.session_manager.run():
        yield


app = FastAPI(title=settings.app_name, lifespan=lifespan)

@app.get("/healthz")
async def healthz() -> JSONResponse:
    return JSONResponse({"status": "ok", "app": settings.app_name, "env": settings.app_env})

app.add_middleware(RequestSizeMiddleware, max_bytes=1_000_000)
app.add_middleware(RateLimitMiddleware)
app.add_middleware(AuthMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET", "POST", "DELETE"],
    allow_headers=["authorization", "content-type"],
    expose_headers=["Mcp-Session-Id"],
)

# Add MCP routes directly (avoids Starlette Mount's trailing-slash redirect)
for route in _mcp_app.routes:
    app.router.routes.append(route)
