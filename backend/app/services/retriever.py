
from pathlib import Path
import json
import numpy as np
import faiss

from sentence_transformers import SentenceTransformer


BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_DIR = BASE_DIR / "data" / "vector_store"

INDEX_FILE = INPUT_DIR / "faiss.index"
METADATA_FILE = INPUT_DIR / "metadata.json"

MODEL_NAME = "intfloat/multilingual-e5-base"

TOP_K = 5
SIMILARITY_THRESHOLD = 0.70


# Load embedding model
print("Loading embedding model...")
model = SentenceTransformer(MODEL_NAME)


# Load FAISS index
print("Loading FAISS index...")
index = faiss.read_index(str(INDEX_FILE))


# Load metadata
with open(METADATA_FILE, "r", encoding="utf-8") as f:
    metadata = json.load(f)


def generate_query_embedding(query):

    query_text = "query: " + query.strip()

    embedding = model.encode(
        [query_text],
        normalize_embeddings=True
    )

    embedding = np.asarray(embedding, dtype="float32")

    return embedding


def retrieve_chunks(query, top_k=TOP_K):

    if not query or not query.strip():
        return []

    query_embedding = generate_query_embedding(query)

    scores, indices = index.search(
        query_embedding,
        top_k
    )

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        if score < SIMILARITY_THRESHOLD:
            continue

        chunk = metadata[idx]

        results.append({
            "chunk_id": chunk["chunk_id"],
            "document_id": chunk["document_id"],
            "page_number": chunk["page_number"],
            "text": chunk["text"],
            "score": float(score)
        })

    return results


if __name__ == "__main__":

    question = input("Enter your question: ")

    results = retrieve_chunks(question)

    print("\nRetrieved Results")
    print("=" * 60)

    if not results:
        print("No sufficiently relevant chunks found.")

    for result in results:

        print(f"\nDocument: {result['document_id']}")
        print(f"Page: {result['page_number']}")
        print(f"Chunk ID: {result['chunk_id']}")
        print(f"Similarity: {result['score']:.4f}")

        print("-" * 60)

        print(result["text"])
