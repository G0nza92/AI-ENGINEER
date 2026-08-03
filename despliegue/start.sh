#!/bin/sh

set -e

echo "Iniciando Medical AI MCP Server..."

export MCP_TRANSPORT=streamable-http
export MCP_HOST=0.0.0.0
export MCP_PORT="${MCP_PORT:-8000}"

python -m adaptadores_mcp.server