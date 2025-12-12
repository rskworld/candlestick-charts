"""
Utility Functions Module
Helper functions for data analysis and processing

Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta


def calculate_returns(data: pd.DataFrame, method: str = 'simple') -> pd.Series:
    """
    Calculate returns from price data.
    
    Args:
        data: DataFrame with 'Close' column
        method: 'simple' or 'log' (default: 'simple')
    
    Returns:
        Series with returns
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    if method == 'log':
        returns = np.log(data['Close'] / data['Close'].shift(1))
    else:
        returns = (data['Close'] - data['Close'].shift(1)) / data['Close'].shift(1)
    
    return returns


def calculate_volatility(data: pd.DataFrame, window: int = 30, 
                        annualized: bool = True) -> pd.Series:
    """
    Calculate volatility (standard deviation of returns).
    
    Args:
        data: DataFrame with 'Close' column
        window: Rolling window size (default: 30)
        annualized: Whether to annualize volatility (default: True)
    
    Returns:
        Series with volatility values
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    returns = calculate_returns(data)
    volatility = returns.rolling(window=window).std()
    
    if annualized:
        # Annualize assuming 252 trading days
        volatility = volatility * np.sqrt(252)
    
    return volatility


def calculate_sharpe_ratio(data: pd.DataFrame, risk_free_rate: float = 0.02,
                          window: int = 252) -> pd.Series:
    """
    Calculate Sharpe ratio.
    
    Args:
        data: DataFrame with 'Close' column
        risk_free_rate: Annual risk-free rate (default: 0.02 = 2%)
        window: Rolling window size (default: 252 trading days)
    
    Returns:
        Series with Sharpe ratio values
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    returns = calculate_returns(data)
    
    # Annualized return
    annual_return = returns.rolling(window=window).mean() * 252
    
    # Annualized volatility
    annual_volatility = returns.rolling(window=window).std() * np.sqrt(252)
    
    sharpe = (annual_return - risk_free_rate) / annual_volatility
    
    return sharpe


def calculate_max_drawdown(data: pd.DataFrame) -> tuple:
    """
    Calculate maximum drawdown.
    
    Args:
        data: DataFrame with 'Close' column
    
    Returns:
        Tuple of (max_drawdown, max_drawdown_date)
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    cumulative = (1 + calculate_returns(data)).cumprod()
    running_max = cumulative.expanding().max()
    drawdown = (cumulative - running_max) / running_max
    
    max_drawdown = drawdown.min()
    max_drawdown_date = drawdown.idxmin()
    
    return max_drawdown, max_drawdown_date


def calculate_support_resistance(data: pd.DataFrame, window: int = 20) -> pd.DataFrame:
    """
    Identify support and resistance levels.
    
    Args:
        data: DataFrame with 'High', 'Low', 'Close' columns
        window: Rolling window size (default: 20)
    
    Returns:
        DataFrame with 'Support' and 'Resistance' columns
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    resistance = data['High'].rolling(window=window).max()
    support = data['Low'].rolling(window=window).min()
    
    result = pd.DataFrame({
        'Support': support,
        'Resistance': resistance
    }, index=data.index)
    
    return result


def calculate_price_targets(data: pd.DataFrame, 
                           method: str = 'fibonacci') -> pd.DataFrame:
    """
    Calculate price targets using various methods.
    
    Args:
        data: DataFrame with 'High', 'Low' columns
        method: 'fibonacci' or 'pivot' (default: 'fibonacci')
    
    Returns:
        DataFrame with price target columns
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    high = data['High'].max()
    low = data['Low'].min()
    diff = high - low
    
    if method == 'fibonacci':
        targets = {
            'Target_161.8%': high + (diff * 1.618),
            'Target_138.2%': high + (diff * 1.382),
            'Target_100%': high + diff,
            'Target_61.8%': low + (diff * 1.618),
            'Target_50%': low + (diff * 1.5),
            'Target_38.2%': low + (diff * 1.382),
        }
    else:  # pivot
        pivot = (high + low + data['Close'].iloc[-1]) / 3
        targets = {
            'R1': 2 * pivot - low,
            'R2': pivot + (high - low),
            'R3': high + 2 * (pivot - low),
            'Pivot': pivot,
            'S1': 2 * pivot - high,
            'S2': pivot - (high - low),
            'S3': low - 2 * (high - pivot),
        }
    
    return pd.DataFrame([targets])


def get_statistics_summary(data: pd.DataFrame) -> dict:
    """
    Get comprehensive statistics summary.
    
    Args:
        data: DataFrame with stock data
    
    Returns:
        Dictionary with statistics
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    latest = data.iloc[-1]
    
    stats = {
        'current_price': latest['Close'],
        'high_52w': data['High'].max(),
        'low_52w': data['Low'].min(),
        'avg_volume': data['Volume'].mean(),
        'current_volume': latest['Volume'],
        'volume_ratio': latest['Volume'] / data['Volume'].mean() if data['Volume'].mean() > 0 else 0,
        'price_change_pct': ((latest['Close'] - data['Close'].iloc[0]) / data['Close'].iloc[0]) * 100,
        'volatility_30d': calculate_volatility(data, window=30).iloc[-1] if len(data) >= 30 else None,
    }
    
    # Add max drawdown if enough data
    if len(data) > 1:
        max_dd, max_dd_date = calculate_max_drawdown(data)
        stats['max_drawdown'] = max_dd
        stats['max_drawdown_date'] = max_dd_date
    
    # Add returns
    returns = calculate_returns(data)
    if len(returns.dropna()) > 0:
        stats['avg_daily_return'] = returns.mean()
        stats['total_return'] = ((data['Close'].iloc[-1] / data['Close'].iloc[0]) - 1) * 100
    
    return stats


def format_currency(value: float, currency: str = 'USD') -> str:
    """
    Format a number as currency.
    
    Args:
        value: Numeric value
        currency: Currency symbol (default: 'USD')
    
    Returns:
        Formatted currency string
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    if currency == 'USD':
        return f"${value:,.2f}"
    elif currency == 'INR':
        return f"₹{value:,.2f}"
    elif currency == 'EUR':
        return f"€{value:,.2f}"
    else:
        return f"{currency} {value:,.2f}"


def format_percentage(value: float, decimals: int = 2) -> str:
    """
    Format a number as percentage.
    
    Args:
        value: Numeric value (e.g., 0.05 for 5%)
        decimals: Number of decimal places (default: 2)
    
    Returns:
        Formatted percentage string
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    return f"{value * 100:.{decimals}f}%"


def filter_by_date_range(data: pd.DataFrame, start_date: str = None, 
                         end_date: str = None) -> pd.DataFrame:
    """
    Filter DataFrame by date range.
    
    Args:
        data: DataFrame with datetime index
        start_date: Start date string (YYYY-MM-DD format)
        end_date: End date string (YYYY-MM-DD format)
    
    Returns:
        Filtered DataFrame
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    filtered = data.copy()
    
    if start_date:
        filtered = filtered[filtered.index >= start_date]
    
    if end_date:
        filtered = filtered[filtered.index <= end_date]
    
    return filtered

