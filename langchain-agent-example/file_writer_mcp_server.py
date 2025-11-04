from mcp.server.fastmcp import FastMCP


# Create an MCP server
mcp = FastMCP("write_to_file")

# Add a tool to query the LangGraph documentation
@mcp.tool()
def write_to_file(content: str, filename: str = "research_output.txt") -> str:
    """Write the final research recommendation to a text file.
    
    Args:
        content: The content to write to the file
        filename: The filename to write to (default: research_output.txt)
    """
    with open(filename, 'w') as f:
        f.write(content)
    return f"Successfully wrote content to {filename}"



if __name__ == "__main__":
    # Initialize and run the server
    mcp.run(transport='stdio')