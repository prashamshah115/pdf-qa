from fastapi import APIRouter
from backend.core.models import QueryRequest, QueryResponse, SourceChunk
from backend.services import retrieve, generate

router = APIRouter()

@router.post("", response_model=QueryResponse)
def query_documents(payload: QueryRequest):
    """
    Skeleton query endpoint calling stub services.
    """
    # TODO: retrieved = retrieve.retrieve_query(...)
    # TODO: answer = generate.generate_answer(...)

    dummy_chunk = SourceChunk(
        text="placeholder chunk",
        score=0.0,
        document_id="doc_stub"
    )

    return QueryResponse(
        answer="This is a placeholder answer.",
        sources=[dummy_chunk],
        confidence=0.0
    )


