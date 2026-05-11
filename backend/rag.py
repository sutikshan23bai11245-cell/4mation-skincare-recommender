from openai import OpenAI

from .db import fetch_product, fetch_products
from .models import ProductMatch, RecommendRequest, RecommendResponse
from .settings import OPENAI_API_KEY, OPENAI_CHAT_MODEL
from .vector_store import search_products


def build_query(request: RecommendRequest) -> str:
    return (
        f"Skin type: {request.skin_type}. "
        f"Concern: {request.concern}. "
        f"Age range: {request.age_range}. "
        f"Routine preference: {request.routine_preference}. "
        "Find suitable 4Mation skincare product categories and routine steps."
    )


def normalize(value: str) -> str:
    return value.lower().replace("-", " ").strip()


def metadata_score(product: dict, request: RecommendRequest, semantic_boost: float = 0.0) -> float:
    concern = normalize(request.concern)
    skin_type = normalize(request.skin_type)
    age_range = normalize(request.age_range)
    concerns = normalize(product["concerns"])
    skin_types = normalize(product["skin_types"])
    age_groups = normalize(product["age_groups"])

    score = semantic_boost * 0.15

    if concern in concerns:
        score += 60
    if skin_type in skin_types:
        score += 25
    if age_range in age_groups:
        score += 10
    if request.routine_preference.lower() == "minimal" and product["category"].lower() in {"cleanser", "sunscreen", "moisturizer"}:
        score += 5

    return round(min(score, 99), 1)


def routine_title(request: RecommendRequest, products: list[dict]) -> str:
    title_map = {
        "Oil Control": "Oil Control Care",
        "Blackheads": "Clear Pore Care",
        "Whiteheads": "Clear Pore Care",
        "Tan": "Sun & Tan Care",
        "Redness": "Calm Skin Care",
        "Flaky Skin": "Barrier Repair Care",
        "Beard Care": "Beard & Skin Care",
    }
    if request.concern in title_map:
        return title_map[request.concern]
    return f"{request.concern} Care"


def routine_steps(request: RecommendRequest, products: list[dict]) -> tuple[list[str], list[str]]:
    names = [product["name"] for product in products]
    primary = names[0] if names else "recommended product"
    sunscreen = "Daily Sunscreen" if "Daily Sunscreen" in names else "sunscreen"
    moisturizer = "Hydrating Moisturizer" if "Hydrating Moisturizer" in names else "moisturizer"

    morning = [
        f"Cleanse with {primary}.",
        f"Balance skin with {moisturizer}.",
        f"Protect with {sunscreen}.",
    ]
    night = [
        f"Cleanse again with {primary}.",
        "Apply the most relevant treatment product if your skin tolerates actives.",
        "Keep the routine consistent and avoid adding too many new products together.",
    ]

    if request.routine_preference.lower() == "minimal":
        return morning[:2] + [morning[-1]], night[:2]
    return morning, night


def fallback_explanation(request: RecommendRequest, products: list[dict]) -> str:
    product_names = ", ".join(product["name"] for product in products[:3])
    return (
        f"For {request.skin_type.lower()} skin with a {request.concern.lower()} concern, "
        f"the system retrieved products related to the selected concern and skin profile: {product_names}. "
        "The recommendation is based on product descriptions, concern tags, skin-type tags, and usage timing. "
        "This is a product-discovery prototype and not medical advice."
    )


def generate_llm_explanation(request: RecommendRequest, products: list[dict]) -> tuple[str, str]:
    if not OPENAI_API_KEY:
        return fallback_explanation(request, products), "fallback-no-api-key"

    product_context = "\n".join(
        f"- {product['name']} ({product['category']}): {product['description']} Usage: {product['usage_notes']}"
        for product in products
    )
    prompt = f"""
You are helping create a safe skincare product-discovery explanation for 4Mation Skins.
Do not make medical claims. Do not diagnose. Keep it concise and professional.

User profile:
- Skin type: {request.skin_type}
- Concern: {request.concern}
- Age range: {request.age_range}
- Routine preference: {request.routine_preference}

Retrieved products:
{product_context}

Write a short explanation for why these product categories fit this profile.
"""

    client = OpenAI(api_key=OPENAI_API_KEY)
    response = client.responses.create(
        model=OPENAI_CHAT_MODEL,
        input=prompt,
    )
    return response.output_text, OPENAI_CHAT_MODEL


def recommend(request: RecommendRequest) -> RecommendResponse:
    query = build_query(request)
    search_results = search_products(query, limit=4)
    semantic_scores = {match["product_id"]: match["score"] for match in search_results}

    scored_products = [
        (metadata_score(product, request, semantic_scores.get(product["product_id"], 0.0)), product)
        for product in fetch_products()
    ]
    scored_products.sort(key=lambda item: item[0], reverse=True)
    products = [product for score, product in scored_products if score > 0][:4]

    product_matches = [
        ProductMatch(
            product_id=product["product_id"],
            name=product["name"],
            category=product["category"],
            product_url=product["product_url"],
            score=scored_products[index][0],
            reason="Selected for your skin profile and primary concern.",
        )
        for index, product in enumerate(products[:3])
    ]

    morning, night = routine_steps(request, products)
    explanation, model_mode = generate_llm_explanation(request, products)
    category = routine_title(request, products)

    return RecommendResponse(
        profile_summary=f"{request.skin_type} skin | {request.concern} concern | {request.age_range} | {request.routine_preference} routine",
        recommended_category=category,
        product_matches=product_matches,
        morning_routine=morning,
        night_routine=night,
        explanation=explanation,
    )
