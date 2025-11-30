# AI Cloud Infrastructure Monitoring & Auto-Healing
🛠️ Real-Time Monitoring • Automated Recovery • Intelligent Health Checks

## OVERVIEW
`This AI Cloud Infrastructure Monitoring & Auto-Healing project delivers an intelligent monitoring engine designed to keep cloud environments healthy and resilient. By tracking key performance metrics and detecting abnormal behavior, it automatically initiates healing actions to prevent system downtime. It reduces manual workloads, improves reliability, and supports smooth infrastructure operations for production-grade environments.

Additionally, the project:

1.Leverages machine learning (Isolation Forest) to detect anomalies in system metrics, enabling proactive interventions before failures occur.

2.Provides automated recovery of critical services, reducing the need for manual troubleshooting.

3.Includes a logging mechanism with time-stamped entries for auditing, debugging, and monitoring historical performance.

4.Offers a modular structure, separating API, service logic, and model training for better maintainability and scalability.

5.Supports API integration for exposing system health and service status, allowing dashboards or external monitoring tools to access real-time updates.

6.Facilitates easy deployment using Docker, making the solution portable and reproducible across different cloud or on-prem environments.

This combination of real-time monitoring, ML-based anomaly detection, and automated recovery ensures that the infrastructure remains highly available, stable, and efficient, demonstrating practical expertise in cloud operations, AI, and DevOps automation.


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

