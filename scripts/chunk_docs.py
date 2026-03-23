def chunk_text(text: str, chunk_size: int = 800, overlap: int = 100) -> list[str]:
    if not text or not text.strip():
        return []

    text = text.strip()
    chunks = []
    start = 0
    text_length = len(text)

    while start < text_length:
        end = start + chunk_size
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

        if start >= text_length:
            break

    return chunks


def chunk_documents(documents: list[dict], chunk_size: int = 800, overlap: int = 100) -> list[dict]:
    chunked_docs = []

    for doc in documents:
        chunks = chunk_text(doc["text"], chunk_size=chunk_size, overlap=overlap)

        for idx, chunk in enumerate(chunks):
            chunked_docs.append(
                {
                    "id": f"{doc['file_name']}_chunk_{idx}",
                    "file_name": doc["file_name"],
                    "source_path": doc["source_path"],
                    "doc_type": doc["doc_type"],
                    "chunk_index": idx,
                    "text": chunk,
                }
            )

    return chunked_docs


if __name__ == "__main__":
    from load_docs import load_documents

    documents = load_documents()
    chunked = chunk_documents(documents)

    print(f"Created {len(chunked)} chunk(s).")
    for item in chunked[:5]:
        print(f"\nID: {item['id']}")
        print(item["text"][:200])