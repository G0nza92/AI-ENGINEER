from retrieval.bm25 import bm25_search
from retrieval.embeddings import encode
from retrieval.hybrid import reciprocal_rank_fusion
from retrieval.vector_store import (
    COLLECTION_NAME,
    get_all_documents,
    get_client,
)


def dense_search(
    client,
    query: str,
    limit: int,
) -> list[dict]:
    """
    Recupera documentos mediante similitud semántica en Qdrant.
    """

    query_vector = encode([query])[0]

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=limit,
        with_payload=True,
    )

    documents = []

    for point in results.points:

        if not point.payload:
            continue

        text = point.payload.get("text")

        if not text:
            continue

        documents.append(
            {
                "id": str(point.id),
                "text": text,
                "dense_score": float(point.score),
            }
        )

    return documents


def retrieve(query: str, limit: int = 3) -> list[dict]:
    """
    Ejecuta recuperación híbrida:

    1. Dense retrieval mediante Qdrant.
    2. Recuperación léxica mediante BM25.
    3. Fusión de rankings mediante RRF.
    """

    if limit < 1:
        raise ValueError(
            "El límite debe ser mayor o igual a 1."
        )

    clean_query = query.strip()

    if not clean_query:
        raise ValueError(
            "La consulta no puede estar vacía."
        )

    # Recuperamos más candidatos que el límite final para que
    # la fusión y el CrossEncoder tengan mayor cobertura.
    candidate_limit = max(limit * 2, 5)

    client = get_client()

    try:

        dense_results = dense_search(
            client=client,
            query=clean_query,
            limit=candidate_limit,
        )

        corpus = get_all_documents(client)

        lexical_results = bm25_search(
            query=clean_query,
            documents=corpus,
            limit=candidate_limit,
        )

    finally:
        client.close()

    return reciprocal_rank_fusion(
        dense_results=dense_results,
        lexical_results=lexical_results,
        limit=candidate_limit,
    )


if __name__ == "__main__":

    docs = retrieve(
        query="What is diabetes?",
        limit=3,
    )

    print(
        f"\nDocumentos híbridos encontrados: "
        f"{len(docs)}\n"
    )

    for index, document in enumerate(docs, start=1):

        print(f"Documento {index}")
        print(f"Fuentes: {document['sources']}")
        print(
            f"Hybrid score: "
            f"{document['hybrid_score']:.6f}"
        )
        print(
            f"Dense score: "
            f"{document['dense_score']}"
        )
        print(
            f"BM25 score: "
            f"{document['bm25_score']}"
        )
        print(document["text"][:300])
        print("-" * 60)