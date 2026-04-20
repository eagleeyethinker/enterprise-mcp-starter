"""
Illustrative OpenAI + MCP client.

This file is intentionally simple so teams can adapt it to the SDK or agent framework
of their choice. The key goal is to show the control flow:
1. discover tools from MCP
2. send user prompt to the LLM
3. call a selected tool
4. feed tool results back to the model

You will need to adapt imports or client plumbing based on the exact host/client SDK
you standardize on internally.
"""

from __future__ import annotations

import json
import os
from typing import Any

import httpx


MCP_URL = os.getenv("MCP_URL", "http://localhost:8000/mcp")
MCP_TOKEN = os.getenv("MCP_TOKEN", "dev-token-1")


def build_headers() -> dict[str, str]:
    return {
        "Authorization": f"Bearer {MCP_TOKEN}",
        "Content-Type": "application/json",
    }


def example_json_rpc_call(method: str, params: dict[str, Any] | None = None, request_id: int = 1) -> dict[str, Any]:
    payload = {
        "jsonrpc": "2.0",
        "id": request_id,
        "method": method,
        "params": params or {},
    }

    with httpx.Client(timeout=30.0) as client:
        response = client.post(MCP_URL, headers=build_headers(), json=payload)
        response.raise_for_status()
        return response.json()


def main() -> None:
    print("This client is a template for integrating a model host with your remote MCP server.")
    print("Use your chosen OpenAI or agent framework SDK to perform the LLM roundtrip.")
    print("Example raw JSON-RPC payload:")
    print(json.dumps({
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/list",
        "params": {}
    }, indent=2))


if __name__ == "__main__":
    main()
