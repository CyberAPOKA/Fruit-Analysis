from __future__ import annotations

import os
import shutil
from pathlib import Path

from app.config import DATASET_PATH
from app.constants.fruit_labels import CLASS_LABELS

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}
STAGING_SPLITS = ("train", "val")


def count_images(folder: Path) -> int:
    if not folder.exists():
        return 0

    return sum(
        1
        for path in folder.iterdir()
        if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
    )


def get_classes_with_images(split: str) -> list[str]:
    split_path = DATASET_PATH / split
    if not split_path.exists():
        return []

    active_classes: list[str] = []

    for class_label in CLASS_LABELS:
        if count_images(split_path / class_label) > 0:
            active_classes.append(class_label)

    return active_classes


def get_trainable_classes() -> list[str]:
    train_classes = set(get_classes_with_images("train"))
    val_classes = set(get_classes_with_images("val"))

    return sorted(train_classes & val_classes)


def _link_or_copy_image(source: Path, target: Path) -> None:
    try:
        os.link(source, target)
    except OSError:
        shutil.copy2(source, target)


def build_staging_dataset(trainable_classes: list[str], staging_path: Path) -> Path:
    """Build a YOLO classification dataset dir with only active classes."""
    if staging_path.exists():
        shutil.rmtree(staging_path)

    for split in STAGING_SPLITS:
        for class_label in trainable_classes:
            source_dir = DATASET_PATH / split / class_label
            target_dir = staging_path / split / class_label

            if count_images(source_dir) == 0:
                continue

            target_dir.mkdir(parents=True, exist_ok=True)

            for image_path in source_dir.iterdir():
                if not image_path.is_file():
                    continue
                if image_path.suffix.lower() not in IMAGE_EXTENSIONS:
                    continue

                _link_or_copy_image(image_path, target_dir / image_path.name)

    return staging_path
