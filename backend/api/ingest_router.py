from fastapi import APIRouter
from backend.core.models import IngestRequest, IngestResponse
from backend.services import parse_pdf, chunk_text, embed, vector_store

router = APIRouter()

@router.post("", response_model=IngestResponse)
def ingest_documents(payload: IngestRequest):
    """
    Skeleton ingestion pipeline.
    Calls service stubs. Returns deterministic placeholder.
    """
    # TODO: iterate over PDF paths
    # raw_text = parse_pdf.extract_text(...)
    # chunks = chunk_text.chunk(...)
    # vectors = embed.embed_texts(...)
    # vector_store.add(chunks, vectors)

    return IngestResponse(
        message="Ingestion stub executed.",
        documents_processed=len(payload.file_paths)
    )


