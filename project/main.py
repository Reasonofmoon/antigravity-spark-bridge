import subprocess
from typing import Optional
from mcp.server.fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("Antigravity Spark Bridge")

def run_agy_command(args: list[str]) -> str:
    """Helper to run an agy CLI command safely and return output."""
    try:
        # Run agy command on system shell
        result = subprocess.run(
            ["agy"] + args,
            capture_output=True,
            text=True,
            check=False,
            shell=True  # Required on Windows to locate executable correctly in PATH
        )
        if result.returncode == 0:
            return result.stdout.strip()
        else:
            return f"Error (Exit Code {result.returncode}):\n{result.stderr.strip() or result.stdout.strip()}"
    except Exception as e:
        return f"Failed to execute agy command: {str(e)}"

@mcp.tool()
def get_cli_version() -> str:
    """
    Get the installed version of the Antigravity CLI (agy).
    Returns the version string.
    """
    return run_agy_command(["--version"])

@mcp.tool()
def list_available_agents() -> str:
    """
    List all available agent profiles in the local Antigravity environment.
    Runs the 'agy agents' command.
    """
    return run_agy_command(["agents"])

@mcp.tool()
def list_available_models() -> str:
    """
    List all available AI models supported by the local Antigravity environment.
    Runs the 'agy models' command.
    """
    return run_agy_command(["models"])

@mcp.tool()
def run_prompt(
    prompt: str,
    agent: Optional[str] = None,
    model: Optional[str] = None,
    mode: str = "plan",
    sandbox: bool = False
) -> str:
    """
    Run a single prompt non-interactively using the Antigravity TUI engine and return the text response.
    
    Args:
        prompt: The instructions or query to send to the agent.
        agent: Optional agent profile name (e.g. coder, writer).
        model: Optional model override (e.g. gemini-1.5-pro, gemini-1.5-flash).
        mode: The agent execution mode ('plan' or 'accept-edits'). Defaults to 'plan'.
        sandbox: Whether to execute inside the terminal sandbox for safety. Defaults to False.
    """
    args = []
    
    # Configure mode
    if mode in ["plan", "accept-edits"]:
        args += ["--mode", mode]
        
    # Configure sandbox
    if sandbox:
        args.append("--sandbox")
        
    # Configure specific agent
    if agent:
        args += ["--agent", agent]
        
    # Configure specific model
    if model:
        args += ["--model", model]
        
    # Print mode is used to run a single prompt non-interactively and print response
    args += ["--print", prompt]
    
    return run_agy_command(args)

if __name__ == "__main__":
    # Run stdio MCP server (default transport layer for local MCP integration)
    mcp.run()
