# src/model/test_model.py
import joblib
import numpy as np

model = joblib.load("models/iso_forest.joblib")

# normal sample
x1 = np.array([[35, 60, 55, 0.01, 0]])
# anomalous sample (very high CPU + latency)
x2 = np.array([[95, 90, 500, 0.5, 3]])

print("Normal sample predict:", model.predict(x1), "score:", model.decision_function(x1))
print("Anomaly sample predict:", model.predict(x2), "score:", model.decision_function(x2))
