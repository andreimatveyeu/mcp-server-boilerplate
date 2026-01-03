# MCP server boilerplate

A minimal MCP server using fastmcp with HTTP transport and Bearer authentication.

## Build and run

```bash
make build
make run
```

The server will start on `http://localhost:4900` with the MCP endpoint at `/mcp`.

## Authentication

The server uses Bearer token authentication.

**Valid token:** `secret123`

Include in requests as:
```
Authorization: Bearer secret123
```

## Available Tool

- `add(a: int, b: int)` - Calculates the sum of two integers

## Implementation Details

The server implements a custom `SimpleTokenVerifier` that validates Bearer tokens against a predefined secret token.
