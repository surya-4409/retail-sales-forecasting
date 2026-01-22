import pandas as pd
import numpy as np
import os

def generate_retail_data():
    # Set seed for reproducibility
    np.random.seed(42)
    
    # Create date range (2 years of daily data)
    dates = pd.date_range(start='2024-01-01', end='2025-12-31', freq='D')
    n = len(dates)
    
    # 1. Base Sales + Linear Trend
    base_sales = 500
    trend = np.linspace(0, 200, n)
    
    # 2. Seasonality (Weekly: weekends are busier)
    # 0=Monday, 5=Saturday, 6=Sunday
    day_of_week = dates.dayofweek
    weekly_seasonality = np.array([0, 10, 20, 30, 50, 100, 90])[day_of_week]
    
    # 3. Seasonality (Monthly: peak in Dec for holidays)
    month = dates.month
    monthly_seasonality = np.sin(2 * np.pi * month / 12) * 50
    
    # 4. Random Noise
    noise = np.random.normal(0, 20, n)
    
    # Combine everything
    sales = base_sales + trend + weekly_seasonality + monthly_seasonality + noise
    
    # Create DataFrame
    df = pd.DataFrame({'Date': dates, 'Sales': sales})
    
    # Add a few missing values to satisfy "data validation" requirements
    df.loc[10:12, 'Sales'] = np.nan
    
    # Ensure directory exists
    os.makedirs('data/raw', exist_ok=True)
    
    # Save to CSV
    df.to_csv('data/raw/daily_retail_sales.csv', index=False)
    print("Dataset generated successfully at data/raw/daily_retail_sales.csv")

if __name__ == "__main__":
    generate_retail_data()