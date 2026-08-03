import os

from mcp.server.fastmcp import FastMCP

from retrieval.retrieve import retrieve


TRANSPORT = os.getenv("MCP_TRANSPORT", "stdio")
MCP_HOST = os.getenv("MCP_HOST", "0.0.0.0")
MCP_PORT = int(os.getenv("MCP_PORT", "8000"))


mcp = FastMCP(
    name="Medical AI Retrieval Server",
    instructions=(
        "Servidor MCP de solo lectura para consultar "
        "documentos médicos almacenados en Qdrant."
    ),
    host=MCP_HOST,
    port=MCP_PORT,
    stateless_http=True,
    json_response=True,
)


@mcp.tool()
def search_medical_documents(
    query: str,
    limit: int = 3,
) -> list[dict]:
    """
    Busca documentos médicos relacionados con una consulta.

    La herramienta es de solo lectura:
    no modifica archivos, bases de datos ni configuraciones.
    """

    clean_query = query.strip()

    if not clean_query:
        raise ValueError("La consulta no puede estar vacía.")

    if limit < 1 or limit > 10:
        raise ValueError(
            "El límite debe estar comprendido entre 1 y 10."
        )

    documents = retrieve(
        query=clean_query,
        limit=limit,
    )

    return [
        {
            "score": round(document["score"], 4),
            "text": document["text"],
        }
        for document in documents
    ]


if __name__ == "__main__":

    if TRANSPORT == "streamable-http":
        mcp.run(transport="streamable-http")
    else:
        mcp.run(transport="stdio")