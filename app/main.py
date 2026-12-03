from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException

from app.model import load_model
from app.schemas import (
    PredictionRequest,
    PredictionResponse
)
from app.services import predict_category


@asynccontextmanager
async def lifespan(app: FastAPI):

    app.state.model = load_model()

    yield
    app.state.model = None


app = FastAPI(
    title="News Classifier API",
    lifespan=lifespan
)


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post(
    "/predict",
    response_model=PredictionResponse
)
def predict(request: PredictionRequest):

    try:
        prediction = predict_category(
            app.state.model,
            request.text
        )

        return PredictionResponse(
            prediction=prediction
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail="Prediction failed"
        ) from e