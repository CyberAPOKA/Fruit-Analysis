SUPPORTED_FRUITS = [
    "banana",
    "apple",
    "mango",
    "tomato",
    "strawberry",
    "orange",
]

SUPPORTED_RIPENESS = [
    "unripe",
    "ripe",
    "rotten",
]

CLASS_LABELS = [
    f"{fruit}_{ripeness}"
    for fruit in SUPPORTED_FRUITS
    for ripeness in SUPPORTED_RIPENESS
]

COCO_FRUIT_MAP = {
    "banana": "banana",
    "apple": "apple",
    "orange": "orange",
}

RIPENESS_SUFFIXES = ("unripe", "rotten", "ripe")


def parse_class_label(label: str) -> tuple[str, str]:
    normalized = label.strip().lower()

    if normalized == "unknown":
        return "unknown", "unknown"

    for suffix in RIPENESS_SUFFIXES:
        suffix_token = f"_{suffix}"
        if normalized.endswith(suffix_token):
            fruit = normalized[: -len(suffix_token)]
            if fruit in SUPPORTED_FRUITS and suffix in SUPPORTED_RIPENESS:
                return fruit, suffix

    return "unknown", "unknown"


def build_class_label(fruit: str, ripeness: str) -> str:
    if fruit == "unknown" or ripeness == "unknown":
        return "unknown"
    return f"{fruit}_{ripeness}"
