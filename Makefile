.PHONY: install dev test run-http run-stdio lint

install:
	python -m pip install -r requirements.txt

dev:
	python -m server.mcp_http_server

run-http:
	python -m server.mcp_http_server

run-stdio:
	python -m server.mcp_stdio_server

test:
	pytest
