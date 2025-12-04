"""
Retrieve pipeline stub.

Flow:
1. embed query
2. search vector store
3. optional rerank via Together Rerank API
"""

from backend.services import embed, vector_store

def retrieve_query(question: str, top_k: int = 5):
    # TODO: embed query → vector_store.search
    # TODO (optional): rerank with Salesforce/LlamaRank-8B
    query_vec = embed.embed_texts([question])[0]
    results = vector_store.vector_store.search(query_vec, top_k=top_k)
    return results


