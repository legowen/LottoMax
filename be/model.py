"""
LottoMax Model Handler
모델 로딩, 예측, 데이터 처리 담당
"""

import numpy as np
import pandas as pd
from typing import Tuple, List, Dict, Optional
import os

class LottoMaxPredictor:
    def __init__(self, model_path: str = "lottomax_model.keras", 
                 data_path: str = "LOTTOMAX.csv"):
        self.model_path = model_path
        self.data_path = data_path
        self.model = None
        self.numbers = None
        self.x_train = None
        
        self._load_model()
        self._load_data()
    
    def _load_model(self):
        """Keras 모델 로드"""
        try:
            import tensorflow as tf
            if os.path.exists(self.model_path):
                self.model = tf.keras.models.load_model(self.model_path)
                print(f"✅ 모델 로드: {self.model_path}")
            else:
                print(f"⚠️ 모델 파일 없음: {self.model_path}")
        except Exception as e:
            print(f"❌ 모델 로드 실패: {e}")
            self.model = None
    
    def _load_data(self):
        """CSV 데이터 로드"""
        try:
            if os.path.exists(self.data_path):
                df = pd.read_csv(self.data_path)
                number_columns = [
                    'NUMBER DRAWN 1', 'NUMBER DRAWN 2', 'NUMBER DRAWN 3',
                    'NUMBER DRAWN 4', 'NUMBER DRAWN 5', 'NUMBER DRAWN 6', 
                    'NUMBER DRAWN 7'
                ]
                self.numbers = df[number_columns].dropna().astype(int).values
                self._prepare_training_data()
                print(f"✅ 데이터 로드: {len(self.numbers)}개 행")
            else:
                print(f"⚠️ 데이터 파일 없음: {self.data_path}")
        except Exception as e:
            print(f"❌ 데이터 로드 실패: {e}")
    
    def _numbers_to_ohbin(self, numbers: np.ndarray) -> np.ndarray:
        """번호 리스트를 원-핫 벡터로 변환 (1~50)"""
        ohbin = np.zeros(50)
        for num in numbers:
            ohbin[int(num) - 1] = 1
        return ohbin
    
    def _prepare_training_data(self):
        """학습 데이터 준비"""
        if self.numbers is None:
            return
        
        ohbins = list(map(self._numbers_to_ohbin, self.numbers))
        x_samples = ohbins[:-1]
        
        self.x_train = np.array(x_samples).reshape(-1, 50, 1)
    
    def predict(self) -> Tuple[List[int], List[float]]:
        """
        다음 회차 번호 예측
        
        Returns:
            (예측 번호 리스트, 각 번호의 확률)
        """
        if self.model is None or self.x_train is None:
            # 시뮬레이션 모드
            numbers = sorted(np.random.choice(range(1, 51), 7, replace=False).tolist())
            return numbers, [0.0] * 7
        
        # 마지막 데이터로 예측
        last_sample = self.x_train[-1].reshape(1, 50, 1)
        pred = self.model.predict(last_sample, verbose=0).flatten()
        
        # 상위 7개 번호 선택
        top_indices = np.argsort(pred)[-7:]
        top_numbers = sorted([int(i + 1) for i in top_indices])
        top_probs = [float(pred[n - 1]) for n in top_numbers]
        
        return top_numbers, top_probs
    
    def predict_with_randomness(self, temperature: float = 1.0) -> Tuple[List[int], List[float]]:
        """
        온도 기반 랜덤성을 추가한 예측
        temperature가 높을수록 더 랜덤한 결과
        """
        if self.model is None or self.x_train is None:
            return self.predict()
        
        last_sample = self.x_train[-1].reshape(1, 50, 1)
        pred = self.model.predict(last_sample, verbose=0).flatten()
        
        # 온도 적용
        pred = np.log(pred + 1e-10) / temperature
        pred = np.exp(pred) / np.sum(np.exp(pred))
        
        # 확률적 샘플링
        selected = np.random.choice(50, 7, replace=False, p=pred)
        numbers = sorted([int(i + 1) for i in selected])
        probs = [float(pred[n - 1]) for n in numbers]
        
        return numbers, probs
    
    def get_frequency_stats(self) -> Dict[str, int]:
        """번호별 출현 빈도 통계"""
        if self.numbers is None:
            return {}
        
        freq = {}
        for i in range(1, 51):
            freq[str(i)] = int(np.sum(self.numbers == i))
        
        return freq
    
    def get_recent_numbers(self, n: int = 10) -> List[List[int]]:
        """최근 n회차 당첨번호"""
        if self.numbers is None:
            return []
        
        return self.numbers[:n].tolist()
    
    def reload_data(self):
        """데이터 다시 로드 (CSV 업데이트 후 호출)"""
        self._load_data()


# 테스트용
if __name__ == "__main__":
    predictor = LottoMaxPredictor()
    
    if predictor.model is not None:
        numbers, probs = predictor.predict()
        print(f"예측 번호: {numbers}")
        print(f"확률: {probs}")
    
    freq = predictor.get_frequency_stats()
    print(f"빈도 통계: {dict(list(freq.items())[:5])}...")
