# src/api/app.py
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import Response
from src.services.healer_service import perform_heal


MODEL_PATH = "models/iso_forest.joblib"

class MetricsInput(BaseModel):
    cpu: float
    memory: float
    latency: float
    error_rate: float
    pod_restarts: int

app = FastAPI(title="Anomaly Detection API")
model = joblib.load(MODEL_PATH)

request_counter = Counter('api_requests_total', 'Total API requests')
latency_hist = Histogram('api_latency_seconds', 'API latency in seconds')

@app.get("/healthz")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(payload: MetricsInput):
    request_counter.inc()
    x = np.array([[payload.cpu, payload.memory, payload.latency, payload.error_rate, payload.pod_restarts]])
    score = float(model.decision_function(x)[0])
    is_anomaly = bool(model.predict(x)[0] == -1)
    return {"anomaly_score": score, "is_anomaly": is_anomaly}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
