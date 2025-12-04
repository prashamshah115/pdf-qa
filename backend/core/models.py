from pydantic import BaseModel
from typing import List, Optional


class IngestRequest(BaseModel):
    file_paths: List[str]


class IngestResponse(BaseModel):
    message: str
    documents_processed: int


class QueryRequest(BaseModel):
    question: str


class SourceChunk(BaseModel):
    text: str
    score: float
    document_id: Optional[str] = None


class QueryResponse(BaseModel):
    answer: str
    sources: List[SourceChunk]
    confidence: float


