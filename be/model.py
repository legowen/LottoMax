"""
LottoMax Model Handler
Handles model loading, prediction, and data processing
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
        """Load Keras model"""
        try:
            import tensorflow as tf
            if os.path.exists(self.model_path):
                self.model = tf.keras.models.load_model(self.model_path)
                print(f"✅ Model loaded: {self.model_path}")
            else:
                print(f"⚠️ Model file not found: {self.model_path}")
        except Exception as e:
            print(f"❌ Model loading failed: {e}")
            self.model = None
    
    def _load_data(self):
        """Load CSV data"""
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
                print(f"✅ Data loaded: {len(self.numbers)} rows")
            else:
                print(f"⚠️ Data file not found: {self.data_path}")
        except Exception as e:
            print(f"❌ Data loading failed: {e}")
    
    def _numbers_to_ohbin(self, numbers: np.ndarray) -> np.ndarray:
        """Convert number list to one-hot vector (1~50)"""
        ohbin = np.zeros(50)
        for num in numbers:
            ohbin[int(num) - 1] = 1
        return ohbin
    
    def _prepare_training_data(self):
        """Prepare training data"""
        if self.numbers is None:
            return
        
        ohbins = list(map(self._numbers_to_ohbin, self.numbers))
        x_samples = ohbins[:-1]
        
        self.x_train = np.array(x_samples).reshape(-1, 50, 1)
    
    def predict(self) -> Tuple[List[int], List[float]]:
        """
        Predict next draw numbers
        
        Returns:
            (predicted numbers list, probability for each number)
        """
        if self.model is None or self.x_train is None:
            # Simulation mode
            numbers = sorted(np.random.choice(range(1, 51), 7, replace=False).tolist())
            return numbers, [0.0] * 7
        
        # Predict using last data
        last_sample = self.x_train[-1].reshape(1, 50, 1)
        pred = self.model.predict(last_sample, verbose=0).flatten()
        
        # Select top 7 numbers
        top_indices = np.argsort(pred)[-7:]
        top_numbers = sorted([int(i + 1) for i in top_indices])
        top_probs = [float(pred[n - 1]) for n in top_numbers]
        
        return top_numbers, top_probs
    
    def predict_with_randomness(self, temperature: float = 1.0) -> Tuple[List[int], List[float]]:
        """
        Prediction with temperature-based randomness
        Higher temperature = more random results
        """
        if self.model is None or self.x_train is None:
            return self.predict()
        
        last_sample = self.x_train[-1].reshape(1, 50, 1)
        pred = self.model.predict(last_sample, verbose=0).flatten()
        
        # Apply temperature
        pred = np.log(pred + 1e-10) / temperature
        pred = np.exp(pred) / np.sum(np.exp(pred))
        
        # Probabilistic sampling
        selected = np.random.choice(50, 7, replace=False, p=pred)
        numbers = sorted([int(i + 1) for i in selected])
        probs = [float(pred[n - 1]) for n in numbers]
        
        return numbers, probs
    
    def get_frequency_stats(self) -> Dict[str, int]:
        """Get frequency statistics for each number"""
        if self.numbers is None:
            return {}
        
        freq = {}
        for i in range(1, 51):
            freq[str(i)] = int(np.sum(self.numbers == i))
        
        return freq
    
    def get_recent_numbers(self, n: int = 10) -> List[List[int]]:
        """Get recent n winning numbers"""
        if self.numbers is None:
            return []
        
        return self.numbers[:n].tolist()
    
    def reload_data(self):
        """Reload data (call after CSV update)"""
        self._load_data()


# For testing
if __name__ == "__main__":
    predictor = LottoMaxPredictor()
    
    if predictor.model is not None:
        numbers, probs = predictor.predict()
        print(f"Predicted numbers: {numbers}")
        print(f"Probabilities: {probs}")
    
    freq = predictor.get_frequency_stats()
    print(f"Frequency stats: {dict(list(freq.items())[:5])}...")
