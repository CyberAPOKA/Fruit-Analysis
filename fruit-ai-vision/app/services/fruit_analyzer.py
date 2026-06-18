from PIL import Image

from app.schemas.prediction_schema import PredictionResponse
from app.services.heuristic_predictor import predict_with_heuristics
from app.services.trained_model_predictor import (
    is_trained_model_available,
    predict_with_trained_model,
)


def get_active_model_mode() -> str:
    return "trained_model" if is_trained_model_available() else "heuristic_fallback"


def analyze_image(image: Image.Image) -> PredictionResponse:
    if is_trained_model_available():
        return predict_with_trained_model(image)

    return predict_with_heuristics(image)
