def reciprocal_rank_fusion(
    dense_results: list[dict],
    lexical_results: list[dict],
    limit: int,
    rrf_k: int = 60,
) -> list[dict]:
    """
    Fusiona rankings dense y BM25 mediante Reciprocal Rank Fusion.

    RRF evita comparar directamente scores de escalas diferentes.
    """

    fused: dict[str, dict] = {}

    rankings = (
        ("dense", dense_results),
        ("bm25", lexical_results),
    )

    for source, results in rankings:

        for rank, document in enumerate(results, start=1):

            document_id = document.get("id") or document["text"]

            if document_id not in fused:
                fused[document_id] = {
                    "id": document_id,
                    "text": document["text"],
                    "dense_score": None,
                    "bm25_score": None,
                    "hybrid_score": 0.0,
                    "sources": [],
                }

            fused_document = fused[document_id]

            fused_document["hybrid_score"] += (
                1.0 / (rrf_k + rank)
            )

            if source not in fused_document["sources"]:
                fused_document["sources"].append(source)

            if source == "dense":
                fused_document["dense_score"] = document.get(
                    "dense_score"
                )

            if source == "bm25":
                fused_document["bm25_score"] = document.get(
                    "bm25_score"
                )

    ranked_documents = sorted(
        fused.values(),
        key=lambda document: document["hybrid_score"],
        reverse=True,
    )

    return [
        {
            **document,
            # Mantener compatibilidad con MCP y código existente.
            "score": document["hybrid_score"],
        }
        for document in ranked_documents[:limit]
    ]