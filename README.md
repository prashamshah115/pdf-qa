# PDF Intelligence Kit 

## What This Is

A lightweight Python + FastAPI backend template I came up with that turns PDFs into a retrieval-ready knowledge base and answers natural language questions using Together AI's inference stack.

Designed to be a plug-in module any enterprise or SaaS product can drop into their existing system.

## Why This Matters

Companies rely on PDFs for everything—policies, contracts, compliance docs, manuals, financials, onboarding, technical documentation, as well as providing users of their apps with the ability to work with PDF's too!
Most teams still answer questions by manually reading them.

Enterprises need a fast, accurate, grounded way to query their documents using natural language.

Together already provides the compute; this kit shows the missing backend glue that turns the primitives already available into an enteprise composite.

## For together

Together offers the ideal primitives for document intelligence already:

- Embeddings → semantic indexing
- LLMs → grounded, controllable answers
- Rerankers → improved retrieval accuracy
- Safety models → enterprise guardrails
- Hosted inference → no infra burden

This kit demonstrates how these components assemble into an application customers can deploy immediately.

## Benefits for Enterprises

- Instant PDF search + Q&A using their real data
- No ML expertise needed
- No GPU or infra to manage
- Consistent answers across teams
- Easy to deploy inside a VPC or internal app
- Can be extended or embedded as a microservice

## Benefits for Together

- A reusable application starter kit that drives sustained inference usage
- Low-friction adoption for enterprise developers
- Foundation for vertical bundles (legal, finance, healthcare, ops)
- Positions Together not just as a model host but as an application platform

## Why Python + FastAPI

- Python is the standard for ML, RAG, and enterprise AI tooling
- FastAPI is modern, async, typed, and deployment-friendly
- Easily embedded into existing systems or shipped as a standalone service
- Simple for engineers to read, extend, and integrate

## How It Works (Architecture Snapshot)

**Ingestion Pipeline**

PDF → text extraction → chunking → Together embeddings → vector index

**Query Pipeline**

query → Together embedding → top-k retrieval → optional rerank → grounded answer via Together LLM

## Key Components

- `parse_pdf.py` — extract text
- `chunk_text.py` — token-aware segmenting
- `embed.py` — Together embeddings
- `vector_store.py` — index abstraction
- `retrieve.py` — embed + search (+ rerank)
- `generate.py` — prompt + Together LLM

Models centralized in `config.py`:

```
EMBEDDING_MODEL="BAAI/bge-large-en-v1.5"
GENERATION_MODEL="meta-llama/Meta-Llama-3.1-70B-Instruct-Turbo"
RERANK_MODEL="Salesforce/LlamaRank-8B"
```

## Vision

This skeleton can evolve into:

- a full enterprise SDK
- vertical document intelligence kits
- first-party integrations for support platforms, legal tools, finance systems
- a standard backend template used by developers building RAG apps on Together

It's small by design, but could be architected to become a core application layer built on top of Together's inference engine.

## Architecture

                 ┌──────────────────────────────┐
                 │        Client Layer          │
                 │  - Internal tools            │
                 │  - SaaS apps                 │
                 │  - Dashboards / UI           │
                 └──────────────┬───────────────┘
                                │
                                ▼
                 ┌──────────────────────────────┐
                 │        API Gateway           │
                 │        (FastAPI)             │
                 │  - /ingest                   │
                 │  - /query                    │
                 └──────────────┬───────────────┘
                                │
                                ▼
                 ┌──────────────────────────────┐
                 │     Document Processing      │
                 │  - PDF → text extraction     │
                 │  - Token-aware chunking      │
                 └──────────────┬───────────────┘
                                │
                                ▼
                 ┌──────────────────────────────┐
                 │    Together Embeddings       │
                 │   BGE-Large-v1.5             │
                 └──────────────┬───────────────┘
                                │
                                ▼
                 ┌──────────────────────────────┐
                 │       Vector Index           │
                 │   - In-memory (FAISS-ready)  │
                 │   - metadata + chunks        │
                 └──────────────┬───────────────┘
                                │
                                ▼
                 ┌──────────────────────────────┐
                 │       Query Pipeline         │
                 │  - embed query (Together)    │
                 │  - top-k similarity search    │
                 │  - optional rerank           │
                 └──────────────┬───────────────┘
                                │
                                ▼
                 ┌──────────────────────────────┐
                 │ Together Reranker (Optional) │
                 │      LlamaRank-8B            │
                 └──────────────┬───────────────┘
                                │
                                ▼
                 ┌──────────────────────────────┐
                 │   Prompt Construction Layer  │
                 │  - context assembly          │
                 │  - grounding + citations     │
                 │  - formatting for LLM        │
                 └──────────────┬───────────────┘
                                │
                                ▼
                 ┌──────────────────────────────┐
                 │     Together LLM Engine      │
                 │ Llama-3.1-70B-Instruct-Turbo │
                 │   (Hosted Inference)         │
                 └──────────────┬───────────────┘
                                │
                                ▼
                 ┌──────────────────────────────┐
                 │     Answer Generation        │
                 │   - grounded result          │
                 │   - citations included       │
                 │   - return JSON              │
                 └──────────────────────────────┘
