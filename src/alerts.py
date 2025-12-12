"""
Alert System Module
Generate alerts based on technical indicators and price movements

Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277
"""

import pandas as pd
from typing import List, Dict
from datetime import datetime


class Alert:
    """Alert class for storing alert information."""
    
    def __init__(self, ticker: str, alert_type: str, message: str, 
                 value: float = None, timestamp: datetime = None):
        # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
        self.ticker = ticker
        self.alert_type = alert_type
        self.message = message
        self.value = value
        self.timestamp = timestamp or datetime.now()
    
    def __str__(self):
        return f"[{self.timestamp.strftime('%Y-%m-%d %H:%M')}] {self.ticker} - {self.alert_type}: {self.message}"
    
    def to_dict(self):
        return {
            'ticker': self.ticker,
            'alert_type': self.alert_type,
            'message': self.message,
            'value': self.value,
            'timestamp': self.timestamp
        }


def check_rsi_alerts(data: pd.DataFrame, ticker: str, 
                    oversold: float = 30, overbought: float = 70) -> List[Alert]:
    """
    Check for RSI-based alerts.
    
    Args:
        data: DataFrame with 'RSI' column
        ticker: Stock ticker symbol
        oversold: Oversold threshold (default: 30)
        overbought: Overbought threshold (default: 70)
    
    Returns:
        List of Alert objects
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    alerts = []
    
    if 'RSI' not in data.columns:
        return alerts
    
    latest = data.iloc[-1]
    rsi = latest['RSI']
    
    if pd.notna(rsi):
        if rsi < oversold:
            alerts.append(Alert(
                ticker=ticker,
                alert_type='RSI_OVERSOLD',
                message=f'RSI is oversold at {rsi:.2f}',
                value=rsi
            ))
        elif rsi > overbought:
            alerts.append(Alert(
                ticker=ticker,
                alert_type='RSI_OVERBOUGHT',
                message=f'RSI is overbought at {rsi:.2f}',
                value=rsi
            ))
    
    return alerts


def check_price_alerts(data: pd.DataFrame, ticker: str,
                      price_target: float = None,
                      percent_change: float = 5.0) -> List[Alert]:
    """
    Check for price-based alerts.
    
    Args:
        data: DataFrame with 'Close' column
        ticker: Stock ticker symbol
        price_target: Target price to alert on
        percent_change: Alert on X% price change (default: 5%)
    
    Returns:
        List of Alert objects
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    alerts = []
    latest = data.iloc[-1]
    current_price = latest['Close']
    
    # Price target alert
    if price_target:
        if current_price >= price_target:
            alerts.append(Alert(
                ticker=ticker,
                alert_type='PRICE_TARGET',
                message=f'Price reached target: ${current_price:.2f}',
                value=current_price
            ))
    
    # Percentage change alert
    if len(data) > 1:
        prev_price = data['Close'].iloc[-2]
        pct_change = ((current_price - prev_price) / prev_price) * 100
        
        if abs(pct_change) >= percent_change:
            direction = 'increased' if pct_change > 0 else 'decreased'
            alerts.append(Alert(
                ticker=ticker,
                alert_type='PRICE_CHANGE',
                message=f'Price {direction} by {abs(pct_change):.2f}%',
                value=pct_change
            ))
    
    # 52-week high/low alert
    high_52w = data['High'].max()
    low_52w = data['Low'].min()
    
    if current_price >= high_52w * 0.98:  # Within 2% of 52-week high
        alerts.append(Alert(
            ticker=ticker,
            alert_type='NEAR_52W_HIGH',
            message=f'Price near 52-week high: ${current_price:.2f}',
            value=current_price
        ))
    
    if current_price <= low_52w * 1.02:  # Within 2% of 52-week low
        alerts.append(Alert(
            ticker=ticker,
            alert_type='NEAR_52W_LOW',
            message=f'Price near 52-week low: ${current_price:.2f}',
            value=current_price
        ))
    
    return alerts


def check_volume_alerts(data: pd.DataFrame, ticker: str,
                       volume_threshold: float = 2.0) -> List[Alert]:
    """
    Check for volume-based alerts.
    
    Args:
        data: DataFrame with 'Volume' column
        ticker: Stock ticker symbol
        volume_threshold: Alert when volume is X times average (default: 2.0)
    
    Returns:
        List of Alert objects
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    alerts = []
    
    if 'Volume' not in data.columns:
        return alerts
    
    latest = data.iloc[-1]
    current_volume = latest['Volume']
    avg_volume = data['Volume'].mean()
    
    if avg_volume > 0:
        volume_ratio = current_volume / avg_volume
        
        if volume_ratio >= volume_threshold:
            alerts.append(Alert(
                ticker=ticker,
                alert_type='HIGH_VOLUME',
                message=f'Unusually high volume: {volume_ratio:.2f}x average',
                value=volume_ratio
            ))
    
    return alerts


def check_pattern_alerts(data: pd.DataFrame, ticker: str) -> List[Alert]:
    """
    Check for candlestick pattern alerts.
    
    Args:
        data: DataFrame with pattern columns
        ticker: Stock ticker symbol
    
    Returns:
        List of Alert objects
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    alerts = []
    
    # Bullish patterns
    bullish_patterns = ['Hammer', 'Bullish_Engulfing', 'Three_White_Soldiers']
    for pattern in bullish_patterns:
        if pattern in data.columns:
            if data[pattern].iloc[-1]:
                alerts.append(Alert(
                    ticker=ticker,
                    alert_type='BULLISH_PATTERN',
                    message=f'{pattern} pattern detected',
                    value=1
                ))
    
    # Bearish patterns
    bearish_patterns = ['Shooting_Star', 'Bearish_Engulfing', 'Three_Black_Crows']
    for pattern in bearish_patterns:
        if pattern in data.columns:
            if data[pattern].iloc[-1]:
                alerts.append(Alert(
                    ticker=ticker,
                    alert_type='BEARISH_PATTERN',
                    message=f'{pattern} pattern detected',
                    value=1
                ))
    
    return alerts


def check_all_alerts(data: pd.DataFrame, ticker: str, 
                    price_target: float = None) -> List[Alert]:
    """
    Check all types of alerts.
    
    Args:
        data: DataFrame with stock data and indicators
        ticker: Stock ticker symbol
        price_target: Optional price target
    
    Returns:
        List of all Alert objects
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    all_alerts = []
    
    # RSI alerts
    all_alerts.extend(check_rsi_alerts(data, ticker))
    
    # Price alerts
    all_alerts.extend(check_price_alerts(data, ticker, price_target))
    
    # Volume alerts
    all_alerts.extend(check_volume_alerts(data, ticker))
    
    # Pattern alerts
    all_alerts.extend(check_pattern_alerts(data, ticker))
    
    return all_alerts


def alerts_to_dataframe(alerts: List[Alert]) -> pd.DataFrame:
    """
    Convert list of alerts to DataFrame.
    
    Args:
        alerts: List of Alert objects
    
    Returns:
        DataFrame with alert information
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    if not alerts:
        return pd.DataFrame()
    
    data = [alert.to_dict() for alert in alerts]
    df = pd.DataFrame(data)
    
    return df

