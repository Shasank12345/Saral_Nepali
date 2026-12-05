
from pathlib import Path
import json
import numpy as np
import faiss


BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_DIR = BASE_DIR / "data" / "embeddings"
OUTPUT_DIR = BASE_DIR / "data" / "vector_store"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def load_embeddings():

    input_file = INPUT_DIR / "embeddings.npz"

    data = np.load(input_file, allow_pickle=False)

    embeddings = data["embeddings"].astype("float32")

    metadata = json.loads(str(data["metadata"]))

    return embeddings, metadata


def create_index(embeddings):

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)

    index.add(embeddings)

    return index


def save_vector_store(index, metadata):

    index_file = OUTPUT_DIR / "faiss.index"
    metadata_file = OUTPUT_DIR / "metadata.json"

    faiss.write_index(index, str(index_file))

    with open(metadata_file, "w", encoding="utf-8") as f:

        json.dump(
            metadata,
            f,
            ensure_ascii=False,
            indent=4
        )

    print(f"FAISS index saved: {index_file}")
    print(f"Metadata saved: {metadata_file}")
    print(f"Total vectors: {index.ntotal}")


def main():

    print("Loading embeddings...")

    embeddings, metadata = load_embeddings()

    print(f"Loaded {len(embeddings)} embeddings")

    print("Creating FAISS index...")

    index = create_index(embeddings)

    save_vector_store(index, metadata)


if __name__ == "__main__":
    main()
