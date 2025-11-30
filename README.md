# AI Cloud Infrastructure Monitoring & Auto-Healing
🛠️ Real-Time Monitoring • Automated Recovery • Intelligent Health Checks

## OVERVIEW
`This AI Cloud Infrastructure Monitoring & Auto-Healing project delivers an intelligent monitoring engine designed to keep cloud environments healthy and resilient. By tracking key performance metrics and detecting abnormal behavior, it automatically initiates healing actions to prevent system downtime. It reduces manual workloads, improves reliability, and supports smooth infrastructure operations for production-grade environments.
## FEATURES
- Real-time monitoring of CPU, memory, and disk usage.
- Automatic service restart for failed critical services.
- Time-stamped logs for tracking monitoring activities.
- Command-line interface for easy execution.

## INSTALLATION
1. Clone the repository:
```bash
git clone https://github.com/Hari1326/AI-Cloud-Infrastructure-Monitoring-Auto-Healing.git


## PROJECT STRUCTURE

AI-Cloud-Infrastructure-Monitoring-Auto-Healing/
│
│   .gitignore
│   Dockerfile
│   requirements.txt
│
├───data
│       metrics.csv
│
├───models
│       iso_forest.joblib
│
└───src
    ├───api
    │   │   app.py
    │   │
    │   └───__pycache__
    │           app.cpython-312.pyc
    │
    ├───model
    │       generate_metrics.py
    │       test_model.py
    │       train.py
    │
    └───services
            healer_service.py
            __pycache__/
                healer_service.cpython-312.pyc

HOW IT WORKS?

1.Metrics are generated (real or simulated) and stored in data/metrics.csv.

2.The model (iso_forest.joblib) analyzes the metrics for anomalies.

3.The API exposes endpoints to check current status or trigger analysis.

4.The Healing Service reacts to detected anomalies and performs corrective actions.

5.Logs and model outputs help track infrastructure health over time

