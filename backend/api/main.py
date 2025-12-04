from fastapi import FastAPI
from backend.api.ingest_router import router as ingest_router
from backend.api.query_router import router as query_router

app = FastAPI(title="Together PDF Q&A Skeleton")

@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(ingest_router, prefix="/ingest")
app.include_router(query_router, prefix="/query")


