from pathlib import Path
import chromadb


class VectorStore:
    def __init__(self, db_path="chroma_db", collection_name="pdf_chunks"):
        self.client = chromadb.PersistentClient(path=str(Path(db_path)))
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            embedding_function=None,
            configuration={"hnsw": {"space": "cosine"}},
        )

    def add_documents(self, chunks, embeddings, source="document.pdf"):
        if len(chunks) != len(embeddings):
            raise ValueError("Each chunk must have exactly one embedding")
        if not chunks:
            return
        vectors = [v.tolist() if hasattr(v, "tolist") else list(v) for v in embeddings]
        ids = [f"{source}:chunk:{i}" for i in range(len(chunks))]
        metadatas = [{"source": source, "chunk_index": i} for i in range(len(chunks))]
        self.collection.upsert(ids=ids, documents=chunks, embeddings=vectors, metadatas=metadatas)

    def search(self, query_embedding, top_k=3):
        if top_k < 1:
            raise ValueError("top_k must be at least 1")
        if self.count() == 0:
            return []
        vector = query_embedding.tolist() if hasattr(query_embedding, "tolist") else list(query_embedding)
        results = self.collection.query(
            query_embeddings=[vector],
            n_results=min(top_k, self.count()),
            include=["documents", "metadatas", "distances"],
        )
        return [
            {"id": doc_id, "text": text, "metadata": metadata, "distance": distance}
            for doc_id, text, metadata, distance in zip(
                results["ids"][0], results["documents"][0],
                results["metadatas"][0], results["distances"][0]
            )
        ]

    def count(self):
        return self.collection.count()
