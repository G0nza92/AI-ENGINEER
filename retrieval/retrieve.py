from retrieval.embeddings import encode
from retrieval.vector_store import (
    get_client,
    COLLECTION_NAME,
)


def retrieve(query: str, limit: int = 3) -> list[dict]:
    """
    Recupera los documentos más similares a la consulta.
    """

    client = get_client()

    query_vector = encode([query])[0]

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=limit,
        with_payload=True,
    )

    client.close()

    documents = []

    for point in results.points:

        documents.append(
            {
                "score": point.score,
                "text": point.payload["text"],
            }
        )

    return documents


if __name__ == "__main__":

    docs = retrieve("What is diabetes?")

    print(f"\nDocumentos encontrados: {len(docs)}\n")

    for i, doc in enumerate(docs, start=1):

        print(f"Documento {i}")
        print(f"Score: {doc['score']:.4f}")
        print(doc["text"][:300])
        print("-" * 60)