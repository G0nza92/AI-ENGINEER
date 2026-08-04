import re

from rank_bm25 import BM25Okapi


def tokenize(text: str) -> list[str]:
    """
    Normaliza y tokeniza texto para BM25.
    """

    return re.findall(
        r"\b\w+\b",
        text.lower(),
        flags=re.UNICODE,
    )


def bm25_search(
    query: str,
    documents: list[dict],
    limit: int,
) -> list[dict]:
    """
    Realiza búsqueda léxica BM25 sobre los documentos.
    """

    if not documents:
        return []

    tokenized_corpus = [
        tokenize(document["text"])
        for document in documents
    ]

    tokenized_query = tokenize(query)

    if not tokenized_query:
        return []

    bm25 = BM25Okapi(tokenized_corpus)

    scores = bm25.get_scores(tokenized_query)

    ranked_indices = sorted(
        range(len(scores)),
        key=lambda index: scores[index],
        reverse=True,
    )[:limit]

    results = []

    for index in ranked_indices:

        score = float(scores[index])

        if score <= 0:
            continue

        document = documents[index]

        results.append(
            {
                "id": document["id"],
                "text": document["text"],
                "bm25_score": score,
            }
        )

    return results