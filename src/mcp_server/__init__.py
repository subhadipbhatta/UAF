"""
FastMCP Server for HCSC Playwright-BDD Framework
================================================

An agentic layer that provides MCP tools for:
- Requirements & BDD generation
- Live browser & DOM exploration
- Code & artifact generation
- Validation & configuration management

Usage:
    python -m mcp_server.server

Or with MCP Inspector:
    mcp dev mcp_server/server.py
"""

import os
import sys

# Add src to path for framework imports
SRC_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if SRC_PATH not in sys.path:
    sys.path.insert(0, SRC_PATH)

# Import FastMCP
try:
    from mcp.server.fastmcp import FastMCP
except ImportError:
    raise ImportError(
        "FastMCP not installed. Install with: pip install fastmcp"
    )

# Initialize FastMCP server
mcp = FastMCP(
    "HCSC Playwright-BDD Framework"
)

# Default project path
DEFAULT_PROJECT_PATH = os.path.join(
    SRC_PATH, "projects", "project_playwright_bdd"
)

__all__ = ["mcp", "SRC_PATH", "DEFAULT_PROJECT_PATH"]
