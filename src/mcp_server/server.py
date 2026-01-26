"""
HCSC Playwright-BDD Framework MCP Server
=========================================

FastMCP server providing tools for:
- Requirements & BDD: Parse user stories, build scenarios, generate features
- Live Browser & DOM: Browser sessions, DOM scanning, network recording
- Code Generation: Page objects, API objects, step definitions
- Validation & Config: Configuration management, code quality, validation

Usage:
    python -m mcp_server.server

Or via MCP client configuration.
"""

import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from mcp_server import mcp

# Import all tool modules to register tools with mcp instance
from mcp_server import tools_requirements
from mcp_server import tools_browser
from mcp_server import tools_generator
from mcp_server import tools_config


def main():
    """Run the MCP server."""
    # Note: Removed print statements as stdout is used for MCP protocol communication
    # Run the MCP server
    mcp.run()


if __name__ == "__main__":
    main()
