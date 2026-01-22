"""
LottoMax AI Backend Server
TensorFlow model serving with FastAPI

How to run:
  pip install fastapi uvicorn tensorflow pandas numpy
  uvicorn app:app --reload --port 8000
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import numpy as np
from typing import List
from model import LottoMaxPredictor

app = FastAPI(
    title="LottoMax AI API",
    description="Deep learning based LottoMax number generation API",
    version="1.0.0"
)

# CORS settings (allow access from React app)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, allow only specific domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Model instance (loaded once at server startup)
predictor = None

class PredictionResponse(BaseModel):
    numbers: List[int]
    probabilities: List[float]
    model_status: str

class HealthResponse(BaseModel):
    status: str
    model_loaded: bool

@app.on_event("startup")
async def load_model():
    """Load model at server startup"""
    global predictor
    try:
        predictor = LottoMaxPredictor(
            model_path="lottomax_model.keras",
            data_path="LOTTOMAX.csv"
        )
        print("✅ Model loaded successfully")
    except Exception as e:
        print(f"⚠️ Model loading failed: {e}")
        print("Running in simulation mode.")

@app.get("/", response_model=HealthResponse)
async def health_check():
    """Check server status"""
    return {
        "status": "healthy",
        "model_loaded": predictor is not None and predictor.model is not None
    }

@app.get("/predict", response_model=PredictionResponse)
async def predict_numbers():
    """Predict next draw numbers"""
    global predictor
    
    if predictor is None:
        # Simulate if model is not available
        numbers = sorted(np.random.choice(range(1, 51), 7, replace=False).tolist())
        return {
            "numbers": numbers,
            "probabilities": [0.0] * 7,
            "model_status": "simulation"
        }
    
    try:
        numbers, probs = predictor.predict()
        return {
            "numbers": numbers,
            "probabilities": probs,
            "model_status": "model"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/frequencies")
async def get_frequencies():
    """Get frequency statistics for each number"""
    if predictor is None or predictor.numbers is None:
        # Return sample data
        return {str(i): np.random.randint(50, 100) for i in range(1, 51)}
    
    return predictor.get_frequency_stats()

@app.post("/update-data")
async def update_data():
    """Update data and optionally retrain model"""
    global predictor
    
    if predictor is None:
        raise HTTPException(status_code=400, detail="Model not initialized")
    
    try:
        predictor.reload_data()
        return {"status": "success", "message": "Data updated successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
