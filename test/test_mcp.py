import asyncio
import os
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.types import TextContent


async def test_mcp_server() -> None:
    """
    Inicia el servidor MCP como subproceso, descubre sus herramientas
    e invoca search_medical_documents.
    """

    environment = os.environ.copy()

    server_params = StdioServerParameters(
        command=sys.executable,
        args=[
            "-m",
            "adaptadores_mcp.server",
        ],
        env=environment,
    )

    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:

            # Handshake obligatorio entre cliente y servidor MCP.
            await session.initialize()

            # Verificar que la herramienta fue publicada.
            tools_result = await session.list_tools()

            tool_names = [
                tool.name
                for tool in tools_result.tools
            ]

            print("\n===== HERRAMIENTAS MCP =====\n")

            for tool_name in tool_names:
                print(f"- {tool_name}")

            expected_tool = "search_medical_documents"

            if expected_tool not in tool_names:
                raise RuntimeError(
                    f"No se encontró la herramienta MCP "
                    f"'{expected_tool}'."
                )

            # Invocar la herramienta a través del protocolo MCP.
            result = await session.call_tool(
                expected_tool,
                arguments={
                    "query": "What is diabetes?",
                    "limit": 3,
                },
            )

            if result.isError:
                raise RuntimeError(
                    "La herramienta MCP devolvió un error."
                )

            print("\n===== RESULTADO MCP =====\n")

            for content in result.content:
                if isinstance(content, TextContent):
                    print(content.text)


def main() -> None:
    try:
        asyncio.run(test_mcp_server())

    except KeyboardInterrupt:
        print("\nPrueba MCP interrumpida por el usuario.")

    except Exception as error:
        print(f"\nError durante la prueba MCP: {error}")
        raise


if __name__ == "__main__":
    main()