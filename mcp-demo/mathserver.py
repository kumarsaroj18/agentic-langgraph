from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Math")

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


@mcp.tool()
def mul(a: int, b: int) -> int:
    """Multiple two numbers."""
    return a * b

# The transport="stdio" argument tells the MCP server to use standard input and output for communication.
# i.e. using standard input and output (stdin and stdout) to receive and respond to the tool function calls.
# This is a common way to run an MCP server, especially in development or testing environments, as it allows for easy interaction and debugging without needing to set up more complex communication protocols.

if __name__ == "__main__":
    mcp.run(transport="stdio")