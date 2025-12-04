"""
LLM answer generation stub.

This skeleton shows the prompt shape and the Together call (commented).
"""

from backend.core import config

def generate_answer(question: str, context_chunks: list[str]) -> str:
    # TODO: Call Together ChatCompletion API
    # Example pseudocode:
    # client = Together(api_key=config.TOGETHER_API_KEY)
    # prompt = f\"\"\"Use ONLY the context to answer:
    #
    # Context:
    # {context_chunks}
    #
    # Question: {question}
    # \"\"\"
    #
    # resp = client.chat.completions.create(
    #     model=config.CHAT_MODEL,
    #     messages=[{"role": "user", "content": prompt}],
    #     safety_model=config.SAFETY_MODEL
    # )
    # return resp.choices[0].message["content"]

    return "placeholder answer"


