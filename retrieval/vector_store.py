from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    VectorParams,
    PointStruct,
)

COLLECTION_NAME = "medical_documents"
VECTOR_SIZE = 384


def get_client() -> QdrantClient:
    """
    Devuelve una conexión a la base vectorial.
    """
    return QdrantClient(path="data/qdrant_db")


def create_collection(client: QdrantClient) -> None:
    """
    Crea la colección si todavía no existe.
    """

    collections = client.get_collections().collections

    exists = any(
        collection.name == COLLECTION_NAME
        for collection in collections
    )

    if exists:
        print(f"La colección '{COLLECTION_NAME}' ya existe.")
        return

    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(
            size=VECTOR_SIZE,
            distance=Distance.COSINE,
        ),
    )

    print(
        f"Colección '{COLLECTION_NAME}' creada correctamente."
    )


def upsert_documents(
    client: QdrantClient,
    ids: list[int],
    vectors: list[list[float]],
    payloads: list[dict],
) -> None:
    """
    Guarda documentos en la colección.
    """

    points = []

    for idx, vector, payload in zip(
        ids,
        vectors,
        payloads,
    ):
        points.append(
            PointStruct(
                id=idx,
                vector=vector,
                payload=payload,
            )
        )

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points,
    )

    print(
        f"{len(points)} documentos almacenados correctamente."
    )


def get_all_documents(
    client: QdrantClient,
) -> list[dict]:
    """
    Recupera todos los documentos y sus identificadores
    desde Qdrant.

    Se utiliza para construir el índice léxico BM25.
    """

    documents = []
    offset = None

    while True:

        points, next_offset = client.scroll(
            collection_name=COLLECTION_NAME,
            limit=100,
            offset=offset,
            with_payload=True,
            with_vectors=False,
        )

        for point in points:

            if not point.payload:
                continue

            text = point.payload.get("text")

            if not text:
                continue

            documents.append(
                {
                    "id": str(point.id),
                    "text": text,
                }
            )

        if next_offset is None:
            break

        offset = next_offset

    return documents


if __name__ == "__main__":

    client = get_client()

    create_collection(client)

    client.close()