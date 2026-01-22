"""
LottoMax AI Backend Server
FastAPI 서버로 TensorFlow 모델 서빙

실행방법:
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
    description="딥러닝 기반 LottoMax 번호 생성 API",
    version="1.0.0"
)

# CORS 설정 (React 앱에서 접근 허용)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 프로덕션에서는 특정 도메인만 허용
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 모델 인스턴스 (서버 시작시 한 번만 로드)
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
    """서버 시작시 모델 로드"""
    global predictor
    try:
        predictor = LottoMaxPredictor(
            model_path="lottomax_model.keras",
            data_path="LOTTOMAX.csv"
        )
        print("✅ 모델 로드 완료")
    except Exception as e:
        print(f"⚠️ 모델 로드 실패: {e}")
        print("시뮬레이션 모드로 실행됩니다.")

@app.get("/", response_model=HealthResponse)
async def health_check():
    """서버 상태 확인"""
    return {
        "status": "healthy",
        "model_loaded": predictor is not None and predictor.model is not None
    }

@app.get("/predict", response_model=PredictionResponse)
async def predict_numbers():
    """다음 회차 번호 예측"""
    global predictor
    
    if predictor is None:
        # 모델이 없으면 시뮬레이션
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
    """번호별 출현 빈도 조회"""
    if predictor is None or predictor.numbers is None:
        # 샘플 데이터 반환
        return {str(i): np.random.randint(50, 100) for i in range(1, 51)}
    
    return predictor.get_frequency_stats()

@app.post("/update-data")
async def update_data():
    """데이터 업데이트 및 모델 재학습 (선택적)"""
    global predictor
    
    if predictor is None:
        raise HTTPException(status_code=400, detail="모델이 초기화되지 않았습니다")
    
    try:
        predictor.reload_data()
        return {"status": "success", "message": "데이터 업데이트 완료"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
