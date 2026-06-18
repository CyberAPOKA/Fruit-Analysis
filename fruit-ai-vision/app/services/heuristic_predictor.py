from __future__ import annotations

from dataclasses import dataclass

import cv2
import numpy as np
from PIL import Image
from ultralytics import YOLO

from app.config import COCO_DETECTION_MODEL
from app.constants.display_labels import get_fruit_display, get_ripeness_display
from app.constants.fruit_labels import COCO_FRUIT_MAP, SUPPORTED_FRUITS, build_class_label
from app.schemas.prediction_schema import PredictionResponse
from app.services.image_service import crop_image, pil_to_numpy


@dataclass
class ColorMetrics:
    green_ratio: float
    yellow_ratio: float
    orange_ratio: float
    red_ratio: float
    brown_ratio: float
    dark_ratio: float
    mean_saturation: float
    mean_value: float


_detection_model: YOLO | None = None


def get_detection_model() -> YOLO:
    global _detection_model

    if _detection_model is None:
        _detection_model = YOLO(COCO_DETECTION_MODEL)

    return _detection_model


def predict_with_heuristics(image: Image.Image) -> PredictionResponse:
    fruit, detection_confidence, region = _detect_fruit(image)

    if fruit == "unknown":
        fruit = _guess_fruit_from_colors(image)
        detection_confidence = 35.0

    if fruit == "unknown":
        return _unknown_response()

    ripeness, ripeness_confidence = _estimate_ripeness(fruit, region)
    confidence = round(min(99.0, (detection_confidence + ripeness_confidence) / 2), 2)
    label = build_class_label(fruit, ripeness)

    return PredictionResponse(
        fruit=fruit,
        ripeness=ripeness,
        label=label,
        fruit_display=get_fruit_display(fruit),
        ripeness_display=get_ripeness_display(ripeness),
        confidence=confidence,
        model_mode="heuristic_fallback",
        model_version=None,
    )


def _detect_fruit(image: Image.Image) -> tuple[str, float, Image.Image]:
    model = get_detection_model()
    results = model.predict(source=image, verbose=False)

    if not results or results[0].boxes is None or len(results[0].boxes) == 0:
        return "unknown", 0.0, image

    boxes = results[0].boxes
    best_fruit = "unknown"
    best_confidence = 0.0
    best_box = None

    for box in boxes:
        class_id = int(box.cls.item())
        class_name = model.names.get(class_id, "")
        mapped_fruit = COCO_FRUIT_MAP.get(class_name)

        if mapped_fruit is None:
            continue

        confidence = float(box.conf.item()) * 100
        if confidence > best_confidence:
            best_confidence = confidence
            best_fruit = mapped_fruit
            xyxy = box.xyxy[0].tolist()
            best_box = tuple(int(value) for value in xyxy)

    if best_box is None:
        return "unknown", 0.0, image

    return best_fruit, best_confidence, crop_image(image, best_box)


def _guess_fruit_from_colors(image: Image.Image) -> str:
    metrics = _compute_color_metrics(pil_to_numpy(image))

    scores = {
        "banana": metrics.yellow_ratio + metrics.green_ratio * 0.4,
        "apple": metrics.red_ratio + metrics.green_ratio * 0.7,
        "mango": metrics.orange_ratio + metrics.yellow_ratio * 0.8,
        "tomato": metrics.red_ratio + metrics.green_ratio * 0.2,
        "strawberry": metrics.red_ratio * 1.2 + metrics.green_ratio * 0.1,
        "orange": metrics.orange_ratio + metrics.yellow_ratio * 0.5,
    }

    fruit, score = max(scores.items(), key=lambda item: item[1])
    return fruit if score > 0.08 else "unknown"


def _estimate_ripeness(fruit: str, region: Image.Image) -> tuple[str, float]:
    metrics = _compute_color_metrics(pil_to_numpy(region))

    estimators = {
        "banana": _estimate_banana_ripeness,
        "apple": _estimate_apple_ripeness,
        "mango": _estimate_mango_ripeness,
        "tomato": _estimate_tomato_ripeness,
        "strawberry": _estimate_strawberry_ripeness,
        "orange": _estimate_orange_ripeness,
    }

    estimator = estimators.get(fruit, _estimate_generic_ripeness)
    return estimator(metrics)


def _compute_color_metrics(image_array: np.ndarray) -> ColorMetrics:
    hsv = cv2.cvtColor(image_array, cv2.COLOR_RGB2HSV)
    total_pixels = max(hsv.shape[0] * hsv.shape[1], 1)

    hue = hsv[:, :, 0]
    saturation = hsv[:, :, 1]
    value = hsv[:, :, 2]

    green_mask = cv2.inRange(hsv, (35, 40, 40), (85, 255, 255))
    yellow_mask = cv2.inRange(hsv, (18, 40, 40), (34, 255, 255))
    orange_mask = cv2.inRange(hsv, (8, 40, 40), (17, 255, 255))
    red_mask1 = cv2.inRange(hsv, (0, 40, 40), (7, 255, 255))
    red_mask2 = cv2.inRange(hsv, (170, 40, 40), (180, 255, 255))
    red_mask = cv2.bitwise_or(red_mask1, red_mask2)
    brown_mask = cv2.inRange(hsv, (5, 30, 20), (20, 255, 120))
    dark_mask = cv2.inRange(hsv, (0, 0, 0), (180, 255, 60))

    return ColorMetrics(
        green_ratio=float(np.count_nonzero(green_mask)) / total_pixels,
        yellow_ratio=float(np.count_nonzero(yellow_mask)) / total_pixels,
        orange_ratio=float(np.count_nonzero(orange_mask)) / total_pixels,
        red_ratio=float(np.count_nonzero(red_mask)) / total_pixels,
        brown_ratio=float(np.count_nonzero(brown_mask)) / total_pixels,
        dark_ratio=float(np.count_nonzero(dark_mask)) / total_pixels,
        mean_saturation=float(np.mean(saturation)),
        mean_value=float(np.mean(value)),
    )


def _estimate_banana_ripeness(metrics: ColorMetrics) -> tuple[str, float]:
    if metrics.brown_ratio > 0.18 or metrics.dark_ratio > 0.22:
        return "rotten", 78.0
    if metrics.green_ratio > 0.35 and metrics.yellow_ratio < 0.2:
        return "unripe", 82.0
    if metrics.yellow_ratio > 0.25 and metrics.brown_ratio > 0.08:
        return "rotten", 76.0
    if metrics.yellow_ratio > 0.18:
        return "ripe", 84.0
    return "unripe", 65.0


def _estimate_apple_ripeness(metrics: ColorMetrics) -> tuple[str, float]:
    if metrics.brown_ratio > 0.2 or metrics.dark_ratio > 0.24:
        return "rotten", 78.0
    if metrics.green_ratio > 0.45 and metrics.red_ratio < 0.08:
        return "unripe", 80.0
    if (metrics.red_ratio > 0.12 or metrics.green_ratio > 0.12) and metrics.brown_ratio > 0.08:
        return "rotten", 74.0
    if metrics.red_ratio > 0.1 or metrics.green_ratio > 0.1:
        return "ripe", 82.0
    return "unripe", 68.0


def _estimate_mango_ripeness(metrics: ColorMetrics) -> tuple[str, float]:
    if metrics.brown_ratio > 0.2 or metrics.dark_ratio > 0.24:
        return "rotten", 78.0
    if metrics.green_ratio > 0.35 and metrics.orange_ratio < 0.1:
        return "unripe", 80.0
    if (metrics.orange_ratio > 0.12 or metrics.yellow_ratio > 0.12) and metrics.brown_ratio > 0.08:
        return "rotten", 75.0
    if metrics.orange_ratio > 0.1 or metrics.yellow_ratio > 0.12 or metrics.red_ratio > 0.08:
        return "ripe", 83.0
    return "unripe", 66.0


def _estimate_tomato_ripeness(metrics: ColorMetrics) -> tuple[str, float]:
    if metrics.brown_ratio > 0.18 or metrics.dark_ratio > 0.22:
        return "rotten", 78.0
    if metrics.green_ratio > 0.3 and metrics.red_ratio < 0.12:
        return "unripe", 82.0
    if metrics.red_ratio > 0.15 and metrics.brown_ratio > 0.08:
        return "rotten", 76.0
    if metrics.red_ratio > 0.12:
        return "ripe", 84.0
    return "unripe", 67.0


def _estimate_strawberry_ripeness(metrics: ColorMetrics) -> tuple[str, float]:
    if metrics.brown_ratio > 0.18 or metrics.dark_ratio > 0.22:
        return "rotten", 78.0
    if metrics.green_ratio > 0.25 and metrics.red_ratio < 0.12:
        return "unripe", 80.0
    if metrics.red_ratio > 0.15 and metrics.brown_ratio > 0.08:
        return "rotten", 75.0
    if metrics.red_ratio > 0.12:
        return "ripe", 83.0
    return "unripe", 66.0


def _estimate_orange_ripeness(metrics: ColorMetrics) -> tuple[str, float]:
    if metrics.brown_ratio > 0.18 or metrics.dark_ratio > 0.22:
        return "rotten", 78.0
    if metrics.green_ratio > 0.35 and metrics.orange_ratio < 0.1:
        return "unripe", 82.0
    if metrics.orange_ratio > 0.12 and metrics.brown_ratio > 0.08:
        return "rotten", 75.0
    if metrics.orange_ratio > 0.1 or metrics.yellow_ratio > 0.12:
        return "ripe", 84.0
    return "unripe", 67.0


def _estimate_generic_ripeness(metrics: ColorMetrics) -> tuple[str, float]:
    if metrics.brown_ratio > 0.18 or metrics.dark_ratio > 0.22:
        return "rotten", 70.0
    if metrics.green_ratio > 0.35:
        return "unripe", 72.0
    if metrics.brown_ratio > 0.08:
        return "rotten", 70.0
    return "ripe", 72.0


def _unknown_response() -> PredictionResponse:
    return PredictionResponse(
        fruit="unknown",
        ripeness="unknown",
        label="unknown",
        fruit_display=get_fruit_display("unknown"),
        ripeness_display=get_ripeness_display("unknown"),
        confidence=0.0,
        model_mode="heuristic_fallback",
        model_version=None,
    )
