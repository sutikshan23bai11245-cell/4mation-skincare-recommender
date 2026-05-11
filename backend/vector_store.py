import chromadb

from .db import fetch_products
from .embeddings import embed_text
from .settings import CHROMA_DIR


COLLECTION_NAME = "products"


def product_document(product: dict) -> str:
    return (
        f"Product: {product['name']}. "
        f"Category: {product['category']}. "
        f"Concerns: {product['concerns']}. "
        f"Skin types: {product['skin_types']}. "
        f"Age groups: {product['age_groups']}. "
        f"When to use: {product['when_to_use']}. "
        f"Description: {product['description']}. "
        f"Ingredients: {product['key_ingredients']}. "
        f"Usage: {product['usage_notes']}. "
        f"Link: {product['product_url']}."
    )


def get_collection():
    CHROMA_DIR.mkdir(parents=True, exist_ok=True)
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    return client.get_or_create_collection(COLLECTION_NAME)


def rebuild_index() -> dict:
    collection = get_collection()
    existing = collection.get()
    if existing.get("ids"):
        collection.delete(ids=existing["ids"])

    products = fetch_products()
    ids: list[str] = []
    documents: list[str] = []
    metadatas: list[dict] = []
    embeddings: list[list[float]] = []
    mode = "local-fallback-embedding"

    for product in products:
        document = product_document(product)
        embedding, mode = embed_text(document)
        ids.append(product["product_id"])
        documents.append(document)
        metadatas.append(
            {
                "name": product["name"],
                "category": product["category"],
                "concerns": product["concerns"],
                "skin_types": product["skin_types"],
                "product_url": product["product_url"],
            }
        )
        embeddings.append(embedding)

    if ids:
        collection.add(ids=ids, documents=documents, metadatas=metadatas, embeddings=embeddings)

    return {"indexed_products": len(ids), "embedding_mode": mode}


def search_products(query: str, limit: int = 3) -> list[dict]:
    collection = get_collection()
    embedding, mode = embed_text(query)
    result = collection.query(query_embeddings=[embedding], n_results=limit)

    matches: list[dict] = []
    ids = result.get("ids", [[]])[0]
    documents = result.get("documents", [[]])[0]
    metadatas = result.get("metadatas", [[]])[0]
    distances = result.get("distances", [[]])[0]

    for index, product_id in enumerate(ids):
        distance = distances[index] if index < len(distances) else 1.0
        score = max(0.0, round((1.0 - min(distance, 1.0)) * 100, 1))
        matches.append(
            {
                "product_id": product_id,
                "document": documents[index],
                "metadata": metadatas[index],
                "distance": distance,
                "score": score,
                "embedding_mode": mode,
            }
        )
    return matches
