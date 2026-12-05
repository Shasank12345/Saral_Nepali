
from pathlib import Path
import re
import json

BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_DIR = BASE_DIR / "data" / "cleaned"
OUTPUT_DIR = BASE_DIR / "data" / "chunked"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# Pages excluded from the active knowledge base
EXCLUDED_PAGES = {
    "dop_kb_001": {
        1, 2, 3, 4
    },

    "dop_kb_003": {
        27, 28, 29,
        31, 32, 33,
        34, 35, 36
    }
}


def read_document(document_id):

    input_file = INPUT_DIR / f"{document_id}.txt"

    with open(input_file, "r", encoding="utf-8") as f:
        text = f.read()

    return extract_pages(text)


def extract_pages(text):

    pattern = r"={10,}\s*PAGE\s+(\d+)\s*={10,}"

    matches = list(re.finditer(pattern, text))

    pages = []

    for i, match in enumerate(matches):

        page_number = int(match.group(1))

        start = match.end()

        if i + 1 < len(matches):
            end = matches[i + 1].start()
        else:
            end = len(text)

        page_text = text[start:end].strip()

        if page_text:
            pages.append({
                "page_number": page_number,
                "text": page_text
            })

    return pages


def create_chunks(text, chunk_size=1200, overlap=200):

    paragraphs = text.split("\n\n")

    chunks = []
    current_chunk = ""

    for paragraph in paragraphs:

        paragraph = paragraph.strip()

        if not paragraph:
            continue

        if len(paragraph) > chunk_size:

            if current_chunk:
                chunks.append(current_chunk)
                current_chunk = ""

            step = chunk_size - overlap
            start = 0

            while start < len(paragraph):

                chunk = paragraph[start:start + chunk_size]

                if len(chunk) < overlap and chunks:
                    chunks[-1] += " " + chunk
                    break

                chunks.append(chunk)
                start += step

            continue

        if not current_chunk:
            current_chunk = paragraph

        elif len(current_chunk) + len(paragraph) + 2 <= chunk_size:
            current_chunk += "\n\n" + paragraph

        else:
            chunks.append(current_chunk)

            overlap_text = current_chunk[-overlap:]

            current_chunk = overlap_text + "\n\n" + paragraph

            if len(current_chunk) > chunk_size:
                current_chunk = paragraph

    if current_chunk:
        chunks.append(current_chunk)

    return chunks


def process_document(document_id):

    pages = read_document(document_id)

    all_chunks = []
    chunk_id = 1

    excluded_pages = EXCLUDED_PAGES.get(document_id, set())

    for page in pages:

        page_number = page["page_number"]

        if page_number in excluded_pages:
            print(f"Skipping page {page_number} of {document_id}")
            continue

        chunks = create_chunks(page["text"])

        for chunk in chunks:

            if not chunk.strip():
                continue

            all_chunks.append({
                "chunk_id": chunk_id,
                "document_id": document_id,
                "page_number": page_number,
                "text": chunk
            })

            chunk_id += 1

    return all_chunks


def save_chunks(document_id, chunks):

    output_file = OUTPUT_DIR / f"{document_id}.json"

    with open(output_file, "w", encoding="utf-8") as f:

        json.dump(
            chunks,
            f,
            ensure_ascii=False,
            indent=4
        )

    print(f"Saved {len(chunks)} chunks: {output_file}")


def main():

    for i in [1, 3]:

        document_id = f"dop_kb_{i:03d}"

        chunks = process_document(document_id)

        save_chunks(document_id, chunks)


if __name__ == "__main__":
    main()
