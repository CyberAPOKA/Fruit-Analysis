# Fruit AI Vision

FastAPI service for fruit ripeness classification using Ultralytics YOLO.

## Modes

1. **trained_model** — uses `models/fruit_ripeness_classifier.pt` when available
2. **heuristic_fallback** — YOLO COCO detection + OpenCV color analysis

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | Service status |
| GET | `/health` | Health + model availability |
| POST | `/predict` | Analyze uploaded image |

## Run locally

```bash
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 9002
```

## Run with Docker

From repository root:

```bash
docker compose up -d fruit-ai-vision
```

## Train a model

1. Add images to `datasets/fruit_ripeness/train`, `val`, and `test`
2. Validate dataset:

```bash
python -m app.training.validate_dataset
```

3. Train classifier:

```bash
python -m app.training.train_classifier
```

4. Output model:

```
models/fruit_ripeness_classifier.pt
```

## Supported fruits

banana, apple, mango, tomato, strawberry, orange

## Supported ripeness states

unripe, ripe, rotten
