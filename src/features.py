import pandas as pd

def create_time_features(df: pd.DataFrame) -> pd.DataFrame:
    """Extracts date-based features from the DataFrame index."""
    df = df.copy()
    df['day_of_week'] = df.index.dayofweek
    df['month'] = df.index.month
    df['year'] = df.index.year
    df['quarter'] = df.index.quarter
    df['is_weekend'] = df['day_of_week'].apply(lambda x: 1 if x >= 5 else 0)
    return df

def create_lag_features(df: pd.DataFrame, lags: list) -> pd.DataFrame:
    """Creates lag features for the 'Sales' column."""
    df = df.copy()
    for lag in lags:
        df[f'sales_lag_{lag}'] = df['Sales'].shift(lag)
    return df.dropna() # Drop rows with NaNs introduced by lagging