import os
from dotenv import load_dotenv

load_dotenv()

TOGETHER_API_KEY = os.getenv("TOGETHER_API_KEY", "missing_key")

# Explicit Together primitives for clarity
EMBEDDING_MODEL = "BAAI/bge-large-en-v1.5"
CHAT_MODEL = "meta-llama/Meta-Llama-3.1-70B-Instruct-Turbo"
RERANK_MODEL = "Salesforce/LlamaRank-8B"
SAFETY_MODEL = "VirtueAI/VirtueGuard-Text-Lite"


