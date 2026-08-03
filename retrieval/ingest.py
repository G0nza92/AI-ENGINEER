import pandas as pd

from retrieval.embeddings import encode
from retrieval.vector_store import (
    get_client,
    create_collection,
    upsert_documents,
)


DATASET_PATH = "data/PubMed_200k_RCT/train.csv"


def load_dataset():

    print("Leyendo dataset...")

    df = pd.read_csv(DATASET_PATH, nrows=1000)

    return df


def build_documents(df):

    documents = []

    grouped = df.groupby("abstract_id")

    for abstract_id, group in grouped:

        group = group.sort_values("line_number")

        text = "\n".join(group["abstract_text"].tolist())

        documents.append(
            {
                "id": int(abstract_id),
                "text": text,
            }
        )

    return documents


def main():

    df = load_dataset()

    documents = build_documents(df)

    print(f"Abstracts encontrados: {len(documents)}")

    texts = [doc["text"] for doc in documents]

    vectors = encode(texts)

    payloads = [
        {
            "text": doc["text"]
        }
        for doc in documents
    ]

    ids = [
        doc["id"]
        for doc in documents
    ]

    client = get_client()

    create_collection(client)

    upsert_documents(
        client,
        ids,
        vectors,
        payloads,
    )

    client.close()


if __name__ == "__main__":
    main()