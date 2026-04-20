# Production Checklist for MCP Servers

## Transport
- Prefer **Streamable HTTP** for remote production deployments
- Prefer **stdio** for local-only deployments
- Keep the `/mcp` endpoint behind an internal gateway or zero-trust edge

## Security
- Require authentication for remote HTTP deployments
- Add role-based or policy-based authorization for state-changing tools
- Mask secrets in logs
- Cap request size
- Apply rate limiting
- Add approval flow for sensitive actions

## Platform
- Add structured logs
- Add traces and metrics
- Add health checks
- Add deployment probes
- Add CI checks and versioning

## Tool Design
- Keep tools narrow and explicit
- Avoid ambiguous names
- Separate read-only from mutating tools
- Make tool descriptions precise
- Add schema validation

## Governance
- Maintain a domain ownership map for each tool
- Record SLAs and support contacts
- Version tools carefully
- Define deprecation policy

## Future Hardening
- OAuth 2.1 for remote enterprise scenarios
- OPA/Cedar policy engine
- Redis-backed distributed rate limiting
- OpenTelemetry export
- SIEM integration
