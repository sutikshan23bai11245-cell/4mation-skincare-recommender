import hashlib
import math

from openai import OpenAI

from .settings import OPENAI_API_KEY, OPENAI_EMBEDDING_MODEL


VECTOR_SIZE = 128


def local_embedding(text: str) -> list[float]:
    """Deterministic fallback embedding so the prototype runs without an API key."""
    vector = [0.0] * VECTOR_SIZE
    tokens = text.lower().replace(",", " ").replace("/", " ").split()
    for token in tokens:
        digest = hashlib.sha256(token.encode("utf-8")).digest()
        index = int.from_bytes(digest[:4], "big") % VECTOR_SIZE
        sign = 1 if digest[4] % 2 == 0 else -1
        vector[index] += sign * (1.0 + len(token) / 10.0)
    norm = math.sqrt(sum(value * value for value in vector)) or 1.0
    return [value / norm for value in vector]


def embed_text(text: str) -> tuple[list[float], str]:
    if not OPENAI_API_KEY:
        return local_embedding(text), "local-fallback-embedding"

    client = OpenAI(api_key=OPENAI_API_KEY)
    response = client.embeddings.create(
        model=OPENAI_EMBEDDING_MODEL,
        input=text,
    )
    return response.data[0].embedding, OPENAI_EMBEDDING_MODEL
