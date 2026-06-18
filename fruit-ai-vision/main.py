from fastapi import FastAPI, File, HTTPException, UploadFile

from app.schemas.prediction_schema import HealthResponse, PredictionResponse
from app.services.fruit_analyzer import analyze_image, get_active_model_mode
from app.services.image_service import load_image_bytes
from app.services.trained_model_predictor import is_trained_model_available

app = FastAPI(title="Fruit AI Vision")


@app.get("/")
def root() -> dict[str, str]:
    return {
        "status": "ok",
        "service": "fruit-ai-vision",
    }


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    model_mode = get_active_model_mode()

    return HealthResponse(
        status="ok",
        service="fruit-ai-vision",
        model_available=is_trained_model_available(),
        model_mode=model_mode,
    )


@app.post("/predict", response_model=PredictionResponse)
async def predict(image: UploadFile = File(...)) -> PredictionResponse:
    if not image.content_type or not image.content_type.startswith("image/"):
        raise HTTPException(status_code=422, detail="File must be an image.")

    content = await image.read()

    try:
        pil_image = load_image_bytes(content)
        return analyze_image(pil_image)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Failed to process image.") from exc
