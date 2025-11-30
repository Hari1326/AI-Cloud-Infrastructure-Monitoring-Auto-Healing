# src/model/generate_metrics.py
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import os

# Make sure data folder exists
os.makedirs("data", exist_ok=True)

def generate_series(n=5000):
    ts = [datetime.utcnow() + timedelta(seconds=10*i) for i in range(n)]
    cpu = np.clip(np.random.normal(30, 5, n) + np.sin(np.linspace(0, 10, n))*5, 0, 100)
    memory = np.clip(np.random.normal(60, 8, n), 0, 100)
    latency = np.clip(np.random.exponential(0.2, n)*100 + np.random.normal(50,10,n), 0, None)
    error_rate = np.random.beta(1,200, n)
    pod_restarts = np.random.poisson(0.01, n)
    return pd.DataFrame({
        "timestamp": ts,
        "cpu": cpu,
        "memory": memory,
        "latency": latency,
        "error_rate": error_rate,
        "pod_restarts": pod_restarts
    })

if __name__ == "__main__":
    df = generate_series()
    df.to_csv("data/metrics.csv", index=False)
    print(f"Generated data/metrics.csv with {len(df)} rows")
