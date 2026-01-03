from fastmcp import FastMCP
from auth import SimpleTokenVerifier

# Create MCP server with Bearer authentication
auth_provider = SimpleTokenVerifier(valid_token="secret123")
mcp = FastMCP("Calculator", auth=auth_provider)


@mcp.tool()
def add(a: int, b: int) -> int:
    """Calculate the sum of two integers."""
    return a + b


if __name__ == "__main__":
    # Run with streamable HTTP transport in stateless mode
    mcp.run(transport="streamable-http", stateless_http=True, host="0.0.0.0", port=4900)
