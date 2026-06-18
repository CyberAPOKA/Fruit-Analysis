from __future__ import annotations

import io

import numpy as np
from PIL import Image, UnidentifiedImageError


def load_image_bytes(file_bytes: bytes) -> Image.Image:
    if not file_bytes:
        raise ValueError("Empty image file.")

    try:
        image = Image.open(io.BytesIO(file_bytes))
        image.verify()
        image = Image.open(io.BytesIO(file_bytes))
    except (UnidentifiedImageError, OSError) as exc:
        raise ValueError("Invalid or corrupted image file.") from exc

    return image.convert("RGB")


def pil_to_numpy(image: Image.Image) -> np.ndarray:
    return np.array(image)


def crop_image(image: Image.Image, box: tuple[int, int, int, int]) -> Image.Image:
    width, height = image.size
    x1, y1, x2, y2 = box
    x1 = max(0, min(width, x1))
    y1 = max(0, min(height, y1))
    x2 = max(0, min(width, x2))
    y2 = max(0, min(height, y2))

    if x2 <= x1 or y2 <= y1:
        return image

    return image.crop((x1, y1, x2, y2))
