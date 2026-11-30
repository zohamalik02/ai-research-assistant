def chunk_text(text: str, chunk_size: int = 500, overlap: int = 100) -> list[str]:
    """Splits a single text string into overlapping character chunks."""
    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")

    chunks: list[str] = []
    start = 0
    text_length = len(text)

    while start < text_length:
        end = start + chunk_size
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        start += chunk_size - overlap

    return chunks


def chunk_documents(
    documents: list[dict[str, str]],
    chunk_size: int = 500,
    overlap: int = 100,
) -> list[dict]:
    """Chunks multiple documents and attaches unique IDs and source metadata to each chunk."""
    all_chunks: list[dict] = []

    for doc in documents:
        filename = doc["filename"]
        text_chunks = chunk_text(doc["text"], chunk_size=chunk_size, overlap=overlap)

        for index, chunk_str in enumerate(text_chunks):
            all_chunks.append({
                "id": f"{filename}_chunk_{index}",
                "text": chunk_str,
                "metadata": {
                    "source": filename,
                    "chunk_index": index,
                },
            })

    return all_chunks