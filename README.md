# Enterprise MCP Starter

An enterprise-ready [Model Context Protocol (MCP)](https://modelcontextprotocol.io) server built with Python and FastMCP. Ships with authentication, rate limiting, request validation, Docker support, and six working example tools covering customer, billing, and operations domains.

## What's included

| Layer | Details |
|---|---|
| **Transport** | Streamable HTTP (`/mcp`) and stdio |
| **Auth** | Bearer token middleware, configurable token list |
| **Rate limiting** | In-memory sliding window per IP |
| **Tools** | 6 example tools (customer profile, balance, support cases, refunds, invoices, incidents) |
| **Testing** | pytest suite for auth and tool logic |
| **Deployment** | Docker, docker-compose, GitHub Actions CI |

---

## Prerequisites

- Python 3.11+
- pip

---

## Install

```bash
git clone https://github.com/eagleeyethinker/enterprise-mcp-starter.git
cd enterprise-mcp-starter

python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows
.venv\Scripts\activate

pip install -r requirements.txt
```

---

## Configure

Copy the example env file and edit as needed:

```bash
cp .env.example .env
```

Key variables in `.env`:

| Variable | Default | Description |
|---|---|---|
| `APP_NAME` | `Enterprise MCP Starter` | Server display name |
| `APP_ENV` | `dev` | Environment label |
| `HOST` | `0.0.0.0` | Bind address |
| `PORT` | `8000` | Bind port |
| `ALLOWED_BEARER_TOKENS` | `dev-token-1` | Comma-separated valid tokens |
| `RATE_LIMIT_REQUESTS` | `60` | Max requests per window |
| `RATE_LIMIT_WINDOW_SECONDS` | `60` | Rate limit window in seconds |
| `MAX_REFUND_AMOUNT` | `1000.0` | Auto-approve refund ceiling |

---

## Run

### HTTP server (Streamable HTTP transport)

```bash
python -m server.mcp_http_server
```

Server starts at `http://localhost:8000`.

### stdio server (for local desktop clients)

```bash
python -m server.mcp_stdio_server
```

---

## Test the API

### Health check (no auth required)

```bash
curl http://localhost:8000/healthz
```

```json
{"status": "ok", "app": "Enterprise MCP Starter", "env": "dev"}
```

### List available tools

```bash
curl -X POST http://localhost:8000/mcp \
  -H "Authorization: Bearer dev-token-1" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}'
```

### Call a tool — get customer profile

```bash
curl -X POST http://localhost:8000/mcp \
  -H "Authorization: Bearer dev-token-1" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"get_customer_profile_tool","arguments":{"customer_id":"1001"}}}'
```

### Call a tool — approve a refund

```bash
curl -X POST http://localhost:8000/mcp \
  -H "Authorization: Bearer dev-token-1" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"approve_refund_tool","arguments":{"customer_id":"1001","amount":250.00,"reason":"Duplicate charge"}}}'
```

### Call a tool — open a support case

```bash
curl -X POST http://localhost:8000/mcp \
  -H "Authorization: Bearer dev-token-1" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"open_support_case_tool","arguments":{"customer_id":"1002","issue":"Cannot log in to the portal","severity":"high"}}}'
```

---

## Available tools

| Tool | Arguments | Description |
|---|---|---|
| `get_customer_profile_tool` | `customer_id` | Returns name, segment, status |
| `get_customer_balance_tool` | `customer_id` | Returns balance and payment status |
| `open_support_case_tool` | `customer_id`, `issue`, `severity` | Creates a support case |
| `approve_refund_tool` | `customer_id`, `amount`, `reason` | Auto-approves if under `MAX_REFUND_AMOUNT`, otherwise flags for human review |
| `lookup_invoice_tool` | `invoice_id` | Returns invoice amount and state |
| `list_open_incidents_tool` | `service_name` | Lists open incidents for `payments` or `search` |

**Sample IDs for testing:**
- Customers: `1001` (Ava Johnson, gold), `1002` (Raj Patel, standard), `1003` (Mia Chen, platinum)
- Invoices: `INV-001` (open), `INV-002` (paid)
- Services: `payments`, `search`

---

## Run tests

```bash
pytest
```

Run with verbose output:

```bash
pytest -v
```

---

## Docker

```bash
# Build and start
docker compose up --build

# Stop
docker compose down
```

The server is available at `http://localhost:8000` after startup.

---

## Use with Claude Desktop (stdio)

Add this to your Claude Desktop config (`claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "enterprise-mcp-starter": {
      "command": "python",
      "args": ["-m", "server.mcp_stdio_server"],
      "cwd": "/absolute/path/to/enterprise-mcp-starter"
    }
  }
}
```

---

## Project structure

```
enterprise-mcp-starter/
├── app/
│   ├── auth.py            # Bearer token authorization
│   ├── config.py          # Pydantic settings from .env
│   ├── middleware.py       # Auth, rate limit, request size middleware
│   ├── models.py          # Request validation models
│   ├── tools.py           # Business logic for all tools
│   └── utils.py           # Shared utilities
├── server/
│   ├── asgi.py            # FastAPI app with lifespan and middleware stack
│   ├── mcp_http_server.py  # Tool registration + HTTP entry point
│   └── mcp_stdio_server.py # Tool registration + stdio entry point
├── clients/
│   └── openai_mcp_client.py # Example LLM client pattern
├── tests/
│   ├── test_auth.py       # Authorization unit tests
│   └── test_tools.py      # Tool logic unit tests
├── examples/              # curl examples, Claude Desktop config, protocol notes
├── docs/                  # Architecture diagrams, production checklist
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
└── requirements.txt
```

---

## Security notes

- **Tokens**: Change `ALLOWED_BEARER_TOKENS` in `.env` before any deployment. Rotate regularly.
- **Rate limiting**: Default is 60 req/min per IP (in-memory). Use Redis-backed limiting in production.
- **HTTPS**: Always terminate TLS in front of this server (nginx, AWS ALB, Cloudflare) in production.
- **Tools**: Review `app/tools.py` and remove or guard any tool not needed for your use case.

See [docs/production_checklist.md](docs/production_checklist.md) for the full hardening checklist.

---

## License

MIT — Copyright (c) 2026 Satish Gopinathan
