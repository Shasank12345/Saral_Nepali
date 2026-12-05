
from pathlib import Path
import json
import numpy as np
from sentence_transformers import SentenceTransformer


BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_DIR = BASE_DIR / "data" / "chunked"
OUTPUT_DIR = BASE_DIR / "data" / "embeddings"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


MODEL_NAME = "intfloat/multilingual-e5-base"

DOCUMENT_IDS = ["dop_kb_001", "dop_kb_003"]


def load_chunks():

    all_chunks = []

    for document_id in DOCUMENT_IDS:

        input_file = INPUT_DIR / f"{document_id}.json"

        with open(input_file, "r", encoding="utf-8") as f:
            chunks = json.load(f)

        all_chunks.extend(chunks)

    return all_chunks


def generate_embeddings(chunks):

    model = SentenceTransformer(MODEL_NAME)

    texts = [
        "passage: " + chunk["text"]
        for chunk in chunks
    ]

    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
        show_progress_bar=True,
        batch_size=16
    )

    return embeddings


def save_embeddings(chunks, embeddings):

    output_file = OUTPUT_DIR / "embeddings.npz"

    metadata = json.dumps(
        chunks,
        ensure_ascii=False
    )

    np.savez_compressed(
        output_file,
        embeddings=embeddings,
        metadata=metadata
    )

    print(f"Saved embeddings: {output_file}")
    print(f"Total embeddings: {len(embeddings)}")
    print(f"Embedding dimensions: {embeddings.shape[1]}")


def main():

    print("Loading chunks...")

    chunks = load_chunks()

    print(f"Loaded {len(chunks)} chunks")

    print("Generating embeddings...")

    embeddings = generate_embeddings(chunks)

    save_embeddings(chunks, embeddings)


if __name__ == "__main__":
    main()
