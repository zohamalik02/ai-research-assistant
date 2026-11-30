import time
import chromadb


class VectorStore:
    def __init__(self, persist_directory: str = "chroma_db", collection_name: str = "knowledge_base"):
        self.client = chromadb.PersistentClient(path=persist_directory)
        self.collection = self.client.get_or_create_collection(name=collection_name)

    def add_chunks(
        self,
        chunks: list[dict],
        embed_fn,
        batch_size: int = 4,
        sleep_seconds: float = 12.0,
    ) -> None:
        """Embeds chunk dictionaries and stores them in ChromaDB with unique IDs and metadata."""
        if not chunks:
            return

        for i in range(0, len(chunks), batch_size):
            batch = chunks[i : i + batch_size]
            ids = [chunk["id"] for chunk in batch]
            documents = [chunk["text"] for chunk in batch]
            metadatas = [chunk["metadata"] for chunk in batch]

            embeddings = embed_fn(documents)

            self.collection.add(
                ids=ids,
                documents=documents,
                embeddings=embeddings,
                metadatas=metadatas,
            )

            if i + batch_size < len(chunks):
                time.sleep(sleep_seconds)

    def query(self, query_embedding: list[float], top_k: int = 4) -> dict:
        """Queries the collection and returns matching documents, metadata, distances, and IDs."""
        return self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            include=["documents", "metadatas", "distances"],
        )

    def count(self) -> int:
        """Returns total number of stored chunks."""
        return self.collection.count()