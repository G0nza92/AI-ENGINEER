from sentence_transformers import CrossEncoder
import sys
MODEL_NAME = "cross-encoder/ms-marco-MiniLM-L-6-v2"

_model = None


def get_model() -> CrossEncoder:
    """
    Carga el modelo una única vez.
    """
    global _model

    if _model is None:
        print(f"Cargando modelo: {MODEL_NAME}",
              file=sys.stderr)
        _model = CrossEncoder(MODEL_NAME)

    return _model


def rerank(query: str, documents: list[dict]) -> list[dict]:
    """
    Reordena los documentos según su relevancia.
    """

    if not documents:
        return []

    model = get_model()

    pairs = [
        (query, doc["text"])
        for doc in documents
    ]

    scores = model.predict(pairs)

    for doc, score in zip(documents, scores):
        doc["rerank_score"] = float(score)

    documents.sort(
        key=lambda x: x["rerank_score"],
        reverse=True,
    )

    return documents


if __name__ == "__main__":

    from retrieval.retrieve import retrieve

    query = "What is diabetes?"

    documents = retrieve(query)

    ranked = rerank(query, documents)

    print("\nResultados reordenados:\n")

    for i, doc in enumerate(ranked, start=1):

        print(f"{i}. Score: {doc['rerank_score']:.4f}")
        print(doc["text"][:200])
        print("-" * 60)