# Streamable HTTP Notes

The official MCP Python SDK documents Streamable HTTP as the recommended transport for production deployments and notes that mounted FastMCP applications typically expose MCP under `/mcp` by default.

This starter follows that pattern:

- health endpoint: `/healthz`
- MCP endpoint: `/mcp`

For browser-based clients, expose `Mcp-Session-Id` via CORS when needed.
