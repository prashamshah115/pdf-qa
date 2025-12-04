"""
Minimal in-memory vector store abstraction.

NOTE: This is a FAISS-ready shape, but no FAISS logic is implemented.
"""

class VectorStore:
    def __init__(self):
        self.chunks = []
        self.vectors = []

    def add(self, chunks: list[str], vectors: list[list[float]]):
        # TODO: integrate FAISS index here
        self.chunks.extend(chunks)
        self.vectors.extend(vectors)

    def search(self, query_vector: list[float], top_k: int = 5):
        # TODO: real similarity search (FAISS or cosine)
        return [("placeholder chunk", 0.0)]

vector_store = VectorStore()


