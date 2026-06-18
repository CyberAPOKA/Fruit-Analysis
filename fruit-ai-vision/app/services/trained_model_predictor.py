from __future__ import annotations

from dataclasses import dataclass

from PIL import Image
from ultralytics import YOLO

from app.config import MODEL_VERSION, TRAINED_MODEL_PATH
from app.constants.display_labels import get_fruit_display, get_ripeness_display
from app.constants.fruit_labels import build_class_label, parse_class_label
from app.schemas.prediction_schema import PredictionResponse


@dataclass
class TrainedModelState:
    model: YOLO
    model_path: str


_model_state: TrainedModelState | None = None


def is_trained_model_available() -> bool:
    return TRAINED_MODEL_PATH.exists()


def get_trained_model() -> TrainedModelState:
    global _model_state

    if not is_trained_model_available():
        raise FileNotFoundError("Trained model file not found.")

    if _model_state is None:
        _model_state = TrainedModelState(
            model=YOLO(str(TRAINED_MODEL_PATH)),
            model_path=str(TRAINED_MODEL_PATH),
        )

    return _model_state


def predict_with_trained_model(image: Image.Image) -> PredictionResponse:
    state = get_trained_model()
    results = state.model.predict(source=image, verbose=False)

    if not results:
        return _unknown_response("trained_model")

    result = results[0]
    if result.probs is None:
        return _unknown_response("trained_model")

    top_index = int(result.probs.top1)
    confidence = round(float(result.probs.top1conf.item()) * 100, 2)
    class_name = state.model.names.get(top_index, "unknown")
    fruit, ripeness = parse_class_label(class_name)

    if fruit == "unknown":
        return _unknown_response("trained_model")

    label = build_class_label(fruit, ripeness)

    return PredictionResponse(
        fruit=fruit,
        ripeness=ripeness,
        label=label,
        fruit_display=get_fruit_display(fruit),
        ripeness_display=get_ripeness_display(ripeness),
        confidence=confidence,
        model_mode="trained_model",
        model_version=MODEL_VERSION,
    )


def _unknown_response(model_mode: str) -> PredictionResponse:
    return PredictionResponse(
        fruit="unknown",
        ripeness="unknown",
        label="unknown",
        fruit_display=get_fruit_display("unknown"),
        ripeness_display=get_ripeness_display("unknown"),
        confidence=0.0,
        model_mode=model_mode,
        model_version=MODEL_VERSION if model_mode == "trained_model" else None,
    )
