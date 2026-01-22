# 🎰 LottoMax AI - Deep Learning Number Generator

A web application that predicts LottoMax numbers using an LSTM deep learning model.

## 📁 Project Structure

```
LottoMax-app/
├── be/                     # Backend
│   ├── app.py              # FastAPI server
│   ├── model.py            # Model loading & prediction logic
│   ├── requirements.txt    # Python dependencies
│   ├── lottomax_model.keras # Trained model (download from Colab)
│   └── LOTTOMAX.csv        # Winning numbers data
├── fe/                     # Frontend
│   └── LottoMax.jsx        # React component
├── data/                   # Data files
└── README.md
```

## 🔄 Workflow Overview

```
┌────────────────────────────────────────────────────────────┐
│  1. Train Model in Colab (one-time or periodic)            │
│     - Upload LOTTOMAX.csv                                  │
│     - Run all notebook cells                               │
│     - Download lottomax_model.keras                        │
└────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌────────────────────────────────────────────────────────────┐
│  2. Place Files in Project                                 │
│     - Copy .keras file to be/ folder                       │
│     - Copy LOTTOMAX.csv to be/ folder                      │
└────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌────────────────────────────────────────────────────────────┐
│  3. Run the App                                            │
│     - Start backend server                                 │
│     - Start frontend app                                   │
│     - User clicks button → API predicts → Display numbers  │
└────────────────────────────────────────────────────────────┘
```

## 🚀 Quick Start

### Step 1: Train Model in Google Colab

1. Open your Colab notebook (`legowen-lottomax v2`)
2. Upload `LOTTOMAX.csv` when prompted
3. Run all cells
4. Download the generated `lottomax_model.keras` file

### Step 2: Backend Setup

```bash
cd be

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy files from Colab
# - lottomax_model.keras
# - LOTTOMAX.csv

# Start server
uvicorn app:app --reload --port 8000
```

### Step 3: Frontend Setup

**Option A: Add to existing React project**
```bash
cp fe/LottoMax.jsx your-react-app/src/components/
```

**Option B: Create new React project**
```bash
npx create-react-app lottomax-frontend
cd lottomax-frontend
npm install axios
# Copy LottoMax.jsx to src/ and import in App.js
```

### Step 4: Connect Frontend to API

Add the API URL to your React component:

```javascript
const API_URL = 'http://localhost:8000';

const handleGenerate = async () => {
  setIsGenerating(true);
  
  try {
    const response = await fetch(`${API_URL}/predict`);
    const data = await response.json();
    setNumbers(data.numbers);
  } catch (error) {
    console.error('API Error:', error);
  }
  
  setIsGenerating(false);
};
```

## 📡 API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | Health check |
| GET | `/predict` | Get predicted numbers |
| GET | `/frequencies` | Get number frequency stats |
| POST | `/update-data` | Reload data after CSV update |

### Example Response

```json
// GET /predict
{
  "numbers": [3, 12, 24, 31, 38, 42, 47],
  "probabilities": [0.082, 0.079, 0.076, 0.071, 0.068, 0.065, 0.062],
  "model_status": "model"
}
```

## 🔄 Update Schedule

| Scenario | Action Required |
|----------|-----------------|
| Weekly new winning numbers | Update CSV only (model retrain optional) |
| Improve model accuracy | Retrain in Colab → Download new .keras |

## 🐳 Docker Deployment (Optional)

```dockerfile
# Dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY be/ .

RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

```bash
docker build -t lottomax-api .
docker run -p 8000:8000 lottomax-api
```

## 📊 Model Architecture

```
Model: Sequential
_________________________________________________________________
Layer (type)                Output Shape              Param #
=================================================================
lstm (LSTM)                 (None, 64)                16,640
dense (Dense)               (None, 50)                3,250
=================================================================
Total params: 19,890
Trainable params: 19,890
```

## 🛠 Tech Stack

- **Backend**: Python, FastAPI, TensorFlow/Keras
- **Frontend**: React
- **Model**: LSTM Neural Network
- **Training**: Google Colab

## ⚠️ Disclaimer

- This app is for **entertainment purposes only**
- The deep learning model learns past patterns but cannot predict the future
- Lottery is a completely random game - no winning guarantee

## 📝 License

MIT License - Feel free to use for personal and educational purposes.
