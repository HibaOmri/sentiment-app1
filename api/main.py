import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from api.schemas import PredictionRequest, PredictionResponse
from api.model import predict

RAG_ENABLED = os.getenv("RAG_ENABLED", "1") != "0"

@asynccontextmanager
async def lifespan(app: FastAPI):
    if RAG_ENABLED:
        from rag.generate import RagPipeline
        app.state.rag = RagPipeline()
    yield

app = FastAPI(title="Sentiment API", lifespan=lifespan)
if RAG_ENABLED:
    from api.rag_router import router as rag_router
    app.include_router(rag_router)

@app.get("/health")
def health():
    return {"status": "OK", "model": "tfidf-logreg (TP2, models/sentiment.joblib)"}

@app.post("/predict", response_model=PredictionResponse)
def predict_endpoint(request: PredictionRequest):
    return {"text": request.text, **predict(request.text)}
