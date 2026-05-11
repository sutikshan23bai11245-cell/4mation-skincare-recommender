from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .db import fetch_products, init_db
from .models import RecommendRequest, RecommendResponse
from .rag import recommend
from .vector_store import rebuild_index


app = FastAPI(
    title="4Mation Skins RAG Recommendation API",
    description="FastAPI backend for SQLite + Chroma + optional OpenAI-powered skincare recommendations.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup() -> None:
    init_db()
    rebuild_index()


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "4Mation recommendation API"}


@app.get("/products")
def products() -> list[dict]:
    return fetch_products()


@app.post("/reindex")
def reindex() -> dict:
    init_db()
    return rebuild_index()


@app.post("/recommend", response_model=RecommendResponse)
def recommend_products(request: RecommendRequest) -> RecommendResponse:
    return recommend(request)
