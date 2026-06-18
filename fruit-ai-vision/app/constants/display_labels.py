FRUIT_DISPLAY_LABELS = {
    "banana": "Banana",
    "apple": "Maçã",
    "mango": "Manga",
    "tomato": "Tomate",
    "strawberry": "Morango",
    "orange": "Laranja",
    "unknown": "Desconhecida",
}

RIPENESS_DISPLAY_LABELS = {
    "unripe": "Verde",
    "ripe": "Madura",
    "rotten": "Podre",
    "unknown": "Desconhecido",
}


def get_fruit_display(fruit: str) -> str:
    return FRUIT_DISPLAY_LABELS.get(fruit, "Desconhecida")


def get_ripeness_display(ripeness: str) -> str:
    return RIPENESS_DISPLAY_LABELS.get(ripeness, "Desconhecido")
