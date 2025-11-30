# src/model/train.py
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from joblib import dump
import os

os.makedirs("models", exist_ok=True)

def train(path="data/metrics.csv", save_path="models/iso_forest.joblib"):
    df = pd.read_csv(path)
    features = ["cpu", "memory", "latency", "error_rate", "pod_restarts"]
    X = df[features].fillna(0)
    
    pipe = Pipeline([
        ("scaler", StandardScaler()),
        ("iforest", IsolationForest(n_estimators=200, contamination=0.01, random_state=42))
    ])
    
    pipe.fit(X)
    dump(pipe, save_path)
    print("Model saved to", save_path)
    return save_path

if __name__ == "__main__":
    train()
