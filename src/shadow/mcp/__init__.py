"""MCP (Model Context Protocol) layer for Shadow."""

from shadow.mcp.client import MCPClient
from shadow.mcp.protocol import MCPError, MCPNotification, MCPRequest, MCPResponse
from shadow.mcp.server import MCPServer
from shadow.mcp.transport import (
    InProcessTransport,
    MCPTransport,
    SSETransport,
    StdioTransport,
    StreamableHTTPTransport,
)

__all__ = [
    "MCPClient",
    "MCPError",
    "MCPNotification",
    "MCPRequest",
    "MCPResponse",
    "MCPServer",
    "MCPTransport",
    "InProcessTransport",
    "SSETransport",
    "StdioTransport",
    "StreamableHTTPTransport",
]
