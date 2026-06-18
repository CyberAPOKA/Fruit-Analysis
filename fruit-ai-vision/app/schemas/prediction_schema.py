from typing import Literal

from pydantic import BaseModel, Field

from app.constants.fruit_labels import SUPPORTED_FRUITS, SUPPORTED_RIPENESS


class PredictionResponse(BaseModel):
    fruit: str
    ripeness: str
    label: str
    fruit_display: str
    ripeness_display: str
    confidence: float
    model_mode: Literal["trained_model", "heuristic_fallback"]
    model_version: str | None
    supported_fruits: list[str] = Field(default_factory=lambda: list(SUPPORTED_FRUITS))
    supported_ripeness: list[str] = Field(default_factory=lambda: list(SUPPORTED_RIPENESS))


class HealthResponse(BaseModel):
    status: str
    service: str
    model_available: bool
    model_mode: Literal["trained_model", "heuristic_fallback"]
