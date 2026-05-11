from pydantic import BaseModel, Field


class RecommendRequest(BaseModel):
    skin_type: str = Field(..., examples=["Oily"])
    concern: str = Field(..., examples=["Acne"])
    age_range: str = Field(..., examples=["20-29"])
    routine_preference: str = Field("Minimal", examples=["Minimal"])


class ProductMatch(BaseModel):
    product_id: str
    name: str
    category: str
    product_url: str
    score: float
    reason: str


class RecommendResponse(BaseModel):
    profile_summary: str
    recommended_category: str
    product_matches: list[ProductMatch]
    morning_routine: list[str]
    night_routine: list[str]
    explanation: str
