# Retail Sales Demand Forecasting 📊

This project implements a robust demand forecasting solution for retail sales. It leverages statistical and machine learning models, tracked and versioned using **MLflow**, and is fully containerized with **Docker** for reproducibility.

## 📈 Model Performance Summary
Based on our experimental tracking in MLflow:
- **Prophet (ML Model):** Test MAPE: **2.46%** (Selected Model)
- **ARIMA (Statistical):** Test MAPE: **6.14%**
- **Validation:** 3-Fold Walk-Forward Average MAPE: **6.47%**

## 🛠️ Tech Stack
- **Time Series:** Statsmodels (ARIMA), Facebook Prophet
- **MLOps:** MLflow (Tracking & Model Registry)
- **Environment:** Docker, Python 3.9

## 🚀 Getting Started
1. **Docker Build:** `docker build -t sales-forecast .`
2. **Run Environment:** `docker run -p 8888:8888 sales-forecast`
3. **MLflow UI:** If using a compatible local environment, run `mlflow ui` to view experiments.