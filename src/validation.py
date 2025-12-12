"""
Data Validation Module
Validate and clean stock data

Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277
"""

import pandas as pd
import numpy as np


def validate_stock_data(data: pd.DataFrame) -> tuple:
    """
    Validate stock data DataFrame.
    
    Args:
        data: DataFrame to validate
    
    Returns:
        Tuple of (is_valid, error_messages)
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    errors = []
    
    # Check if empty
    if data.empty:
        errors.append("DataFrame is empty")
        return False, errors
    
    # Check required columns
    required_cols = ['Open', 'High', 'Low', 'Close', 'Volume']
    missing_cols = [col for col in required_cols if col not in data.columns]
    if missing_cols:
        errors.append(f"Missing required columns: {missing_cols}")
        return False, errors
    
    # Check for negative prices
    price_cols = ['Open', 'High', 'Low', 'Close']
    for col in price_cols:
        if (data[col] < 0).any():
            errors.append(f"Negative values found in {col}")
    
    # Check High >= Low
    if (data['High'] < data['Low']).any():
        errors.append("High price is less than Low price in some rows")
    
    # Check High >= Close >= Low and High >= Open >= Low
    if (data['High'] < data['Close']).any() or (data['Close'] < data['Low']).any():
        errors.append("Close price is outside High-Low range in some rows")
    
    if (data['High'] < data['Open']).any() or (data['Open'] < data['Low']).any():
        errors.append("Open price is outside High-Low range in some rows")
    
    # Check for zero volume (might be valid but warn)
    zero_volume = (data['Volume'] == 0).sum()
    if zero_volume > len(data) * 0.1:  # More than 10% zero volume
        errors.append(f"High number of zero volume days: {zero_volume}")
    
    is_valid = len(errors) == 0
    return is_valid, errors


def clean_stock_data(data: pd.DataFrame) -> pd.DataFrame:
    """
    Clean stock data by removing invalid rows.
    
    Args:
        data: DataFrame to clean
    
    Returns:
        Cleaned DataFrame
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    df = data.copy()
    
    # Remove rows with NaN in critical columns
    df = df.dropna(subset=['Open', 'High', 'Low', 'Close'])
    
    # Fix High < Low issues
    invalid_high_low = df['High'] < df['Low']
    if invalid_high_low.any():
        # Swap High and Low if High < Low
        df.loc[invalid_high_low, ['High', 'Low']] = df.loc[invalid_high_low, ['Low', 'High']].values
    
    # Clamp Open and Close to High-Low range
    df['Open'] = df[['Open', 'High', 'Low']].apply(
        lambda x: np.clip(x['Open'], x['Low'], x['High']), axis=1
    )
    df['Close'] = df[['Close', 'High', 'Low']].apply(
        lambda x: np.clip(x['Close'], x['Low'], x['High']), axis=1
    )
    
    # Remove negative prices
    price_cols = ['Open', 'High', 'Low', 'Close']
    for col in price_cols:
        df.loc[df[col] < 0, col] = np.nan
    
    # Remove rows with any remaining NaN
    df = df.dropna(subset=price_cols)
    
    # Remove duplicate dates
    df = df[~df.index.duplicated(keep='first')]
    
    # Sort by date
    df = df.sort_index()
    
    return df


def validate_indicator_data(data: pd.DataFrame, indicator: str) -> bool:
    """
    Validate indicator data.
    
    Args:
        data: DataFrame with indicator data
        indicator: Indicator name
    
    Returns:
        True if valid, False otherwise
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    if indicator not in data.columns:
        return False
    
    indicator_data = data[indicator].dropna()
    
    if len(indicator_data) == 0:
        return False
    
    # Check for infinite values
    if np.isinf(indicator_data).any():
        return False
    
    return True

