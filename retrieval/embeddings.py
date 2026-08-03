from sentence_transformers import SentenceTransformer
import sys

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

_model = None


def get_model() -> SentenceTransformer:
    """
    Carga el modelo una única vez.
    """
    global _model

    if _model is None:
        print(f"Cargando modelo: {MODEL_NAME}",
              file=sys.stderr,
              )
        _model = SentenceTransformer(MODEL_NAME)

    return _model


def encode(texts: list[str]) -> list[list[float]]:
    """
    Genera embeddings para una lista de textos.
    """

    model = get_model()

    embeddings = model.encode(
        texts,
        show_progress_bar=True,
        convert_to_numpy=True,
    )

    return embeddings.tolist()


if __name__ == "__main__":

    vectors = encode([
        "What is diabetes?",
        "Treatment of hypertension."
    ])

    print(f"Vectores generados: {len(vectors)}")
    print(f"Dimensión: {len(vectors[0])}")