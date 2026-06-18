from __future__ import annotations

from pathlib import Path

from app.config import DATASET_PATH, IDEAL_IMAGES_PER_CLASS, MIN_RECOMMENDED_IMAGES_PER_CLASS
from app.constants.fruit_labels import CLASS_LABELS
from app.training.dataset_utils import count_images, get_trainable_classes

SPLITS = ("train", "val", "test")


def validate_dataset() -> bool:
    trainable_classes = get_trainable_classes()

    print("Validating fruit ripeness dataset...")
    print(f"Dataset path: {DATASET_PATH}")
    print(f"Configured classes: {len(CLASS_LABELS)}")
    print(f"Trainable classes (train + val with images): {len(trainable_classes)}")
    print("")

    if not trainable_classes:
        print("[ERROR] No classes with images in both train and val.")
        return False

    print("Trainable classes:")
    for class_label in trainable_classes:
        print(f"  - {class_label}")
    print("")

    is_valid = True
    has_warnings = False

    for split in SPLITS:
        split_path = DATASET_PATH / split
        if not split_path.exists():
            print(f"[ERROR] Missing split folder: {split_path}")
            is_valid = False
            continue

        print(f"Split: {split}")
        for class_label in CLASS_LABELS:
            class_path = split_path / class_label
            image_count = count_images(class_path)

            if not class_path.exists():
                print(f"  [SKIP] Missing folder: {class_label}")
                continue

            if image_count == 0:
                if class_label in trainable_classes:
                    status = "ERROR (empty)"
                    is_valid = False
                else:
                    status = "SKIP (empty)"
                print(f"  {class_label}: 0 images [{status}]")
                continue

            status = "OK"
            if image_count < MIN_RECOMMENDED_IMAGES_PER_CLASS:
                status = f"WARN (< {MIN_RECOMMENDED_IMAGES_PER_CLASS})"
                has_warnings = True
            elif image_count < IDEAL_IMAGES_PER_CLASS:
                status = f"OK (< ideal {IDEAL_IMAGES_PER_CLASS})"

            print(f"  {class_label}: {image_count} images [{status}]")

        print("")

    print("Recommendations:")
    print(f"- Minimum for academic projects: {MIN_RECOMMENDED_IMAGES_PER_CLASS} images per class")
    print(f"- Recommended: {IDEAL_IMAGES_PER_CLASS} images per class")
    print("- Classes without images in train and val are skipped during training")
    print("")

    if is_valid:
        if has_warnings:
            print("Dataset validation passed with warnings.")
        else:
            print("Dataset validation passed.")
    else:
        print("Dataset validation failed.")

    return is_valid


if __name__ == "__main__":
    raise SystemExit(0 if validate_dataset() else 1)
