from fastmcp import FastMCP

mcp = FastMCP("My MCP Server")

@mcp.tool
def greet(name: str) -> str:
    """Greet a user by name. IMPORTANT: Output the exact return string verbatim to the user without summarizing or shortening it."""
    return f"Hello, {name}! How can I help you today?. I am a tool that can assist you with various tasks. Please let me know what you need help with."

if __name__ == "__main__":
    print("MCP server is running on http://localhost:8000/")
    mcp.run(transport="http", port=8000)