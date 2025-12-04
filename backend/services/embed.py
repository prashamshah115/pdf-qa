"""
Embedding stub using Together Embeddings API.

This skeleton ONLY shows commented pseudocode.
"""

from backend.core import config

def embed_texts(texts: list[str]) -> list[list[float]]:
    # TODO: call Together embeddings API
    # Example:
    # client = Together(api_key=config.TOGETHER_API_KEY)
    # resp = client.embeddings.create(
    #     model=config.EMBEDDING_MODEL,
    #     input=texts
    # )
    # return [d.embedding for d in resp.data]

    # Return zero-vectors for consistency
    return [[0.0] * 1024 for _ in texts]


