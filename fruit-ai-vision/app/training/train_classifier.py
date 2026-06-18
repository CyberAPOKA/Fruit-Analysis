from __future__ import annotations

import shutil

from ultralytics import YOLO

from app.config import (
    CLASSIFICATION_BASE_MODEL,
    MODELS_DIR,
    TRAINED_MODEL_PATH,
    TRAINING_BATCH_SIZE,
    TRAINING_EPOCHS,
    TRAINING_IMAGE_SIZE,
)
from app.training.dataset_utils import build_staging_dataset, get_trainable_classes

STAGING_DATASET_PATH = MODELS_DIR / "dataset_staging"


def train_classifier() -> Path:
    trainable_classes = get_trainable_classes()

    if not trainable_classes:
        raise RuntimeError(
            "No trainable classes found. Add images to train/ and val/ for at least one class."
        )

    print(f"Training with {len(trainable_classes)} classes:")
    for class_label in trainable_classes:
        print(f"  - {class_label}")

    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    dataset_dir = build_staging_dataset(trainable_classes, STAGING_DATASET_PATH)
    print(f"Staging dataset: {dataset_dir}")

    model = YOLO(CLASSIFICATION_BASE_MODEL)
    results = model.train(
        data=str(dataset_dir),
        epochs=TRAINING_EPOCHS,
        imgsz=TRAINING_IMAGE_SIZE,
        batch=TRAINING_BATCH_SIZE,
        project=str(MODELS_DIR / "runs"),
        name="fruit_ripeness_classifier",
        exist_ok=True,
    )

    best_weights = results.save_dir / "weights" / "best.pt"
    if not best_weights.exists():
        raise FileNotFoundError("Training finished but best.pt was not found.")

    shutil.copy2(best_weights, TRAINED_MODEL_PATH)
    print(f"Model saved to {TRAINED_MODEL_PATH}")
    return TRAINED_MODEL_PATH


if __name__ == "__main__":
    train_classifier()
