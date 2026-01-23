
# 📈 Retail Sales Forecasting & MLOps

## Project Overview
This project delivers a robust time series forecasting pipeline for retail sales demand. It demonstrates a full ML lifecycle, including data validation, exploratory analysis (EDA), feature engineering, and automated experiment tracking.

## 📊 Performance Summary
| Model | Type | MAPE | RMSE |
| :--- | :--- | :--- | :--- |
| **ARIMA** | Statistical | 6.14% | 56.38 |
| **Prophet** | Machine Learning | 2.46% | 22.86 |

**Selected Model:** **Prophet** (Registered as `RetailDemandForecaster` v2)

## 🛠️ Tech Stack
- **Modeling:** statsmodels (ARIMA), Facebook Prophet
- **Tracking:** MLflow (Experiment tracking & Model Registry)
- **Containerization:** Docker
- **Environment:** Python 3.9+

## 🚀 How to Run
1. **Docker (Recommended):**
   ```bash
   docker build -t retail-sales .
   docker run -p 8888:8888 retail-sales

```

2. **Local:**
```bash
pip install -r requirements.txt
# To view results if UI is incompatible with your OS:
# Use mlflow.search_runs() within the notebook.

```
✍️ Author
BILLAKURTI VENKATA SURYANARAYANA

Roll : 23MH1A4409

Project Role: Data Scientist & MLOps Engineer

Date: January 2024


