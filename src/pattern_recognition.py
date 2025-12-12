"""
Candlestick Pattern Recognition Module
Identifies common candlestick patterns in stock data

Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277
"""

import pandas as pd
import numpy as np


def get_candle_body(row: pd.Series) -> tuple:
    """
    Calculate candle body size and position.
    
    Args:
        row: Single row of stock data
    
    Returns:
        Tuple of (body_size, body_top, body_bottom, is_bullish)
    """
    body_size = abs(row['Close'] - row['Open'])
    body_top = max(row['Open'], row['Close'])
    body_bottom = min(row['Open'], row['Close'])
    is_bullish = row['Close'] > row['Open']
    
    return body_size, body_top, body_bottom, is_bullish


def get_candle_shadows(row: pd.Series) -> tuple:
    """
    Calculate upper and lower shadows.
    
    Args:
        row: Single row of stock data
    
    Returns:
        Tuple of (upper_shadow, lower_shadow)
    """
    body_top = max(row['Open'], row['Close'])
    body_bottom = min(row['Open'], row['Close'])
    
    upper_shadow = row['High'] - body_top
    lower_shadow = body_bottom - row['Low']
    
    return upper_shadow, lower_shadow


def detect_doji(data: pd.DataFrame, threshold: float = 0.1) -> pd.Series:
    """
    Detect Doji candlestick patterns.
    
    Args:
        data: DataFrame with stock data
        threshold: Maximum body size relative to range (default: 0.1)
    
    Returns:
        Series with boolean values indicating Doji patterns
    """
    range_size = data['High'] - data['Low']
    body_size = abs(data['Close'] - data['Open'])
    
    doji = (body_size / range_size) <= threshold
    doji = doji & (range_size > 0)
    
    return doji


def detect_hammer(data: pd.DataFrame) -> pd.Series:
    """
    Detect Hammer candlestick patterns.
    
    Args:
        data: DataFrame with stock data
    
    Returns:
        Series with boolean values indicating Hammer patterns
    """
    body_size, body_top, body_bottom, is_bullish = zip(*data.apply(get_candle_body, axis=1))
    upper_shadow, lower_shadow = zip(*data.apply(get_candle_shadows, axis=1))
    
    body_size = pd.Series(body_size, index=data.index)
    lower_shadow = pd.Series(lower_shadow, index=data.index)
    upper_shadow = pd.Series(upper_shadow, index=data.index)
    range_size = data['High'] - data['Low']
    
    hammer = (
        (lower_shadow >= 2 * body_size) &
        (upper_shadow <= body_size * 0.1) &
        (range_size > 0)
    )
    
    return pd.Series(hammer, index=data.index)


def detect_shooting_star(data: pd.DataFrame) -> pd.Series:
    """
    Detect Shooting Star candlestick patterns.
    
    Args:
        data: DataFrame with stock data
    
    Returns:
        Series with boolean values indicating Shooting Star patterns
    """
    body_size, body_top, body_bottom, is_bullish = zip(*data.apply(get_candle_body, axis=1))
    upper_shadow, lower_shadow = zip(*data.apply(get_candle_shadows, axis=1))
    
    body_size = pd.Series(body_size, index=data.index)
    lower_shadow = pd.Series(lower_shadow, index=data.index)
    upper_shadow = pd.Series(upper_shadow, index=data.index)
    range_size = data['High'] - data['Low']
    
    shooting_star = (
        (upper_shadow >= 2 * body_size) &
        (lower_shadow <= body_size * 0.1) &
        (range_size > 0)
    )
    
    return pd.Series(shooting_star, index=data.index)


def detect_engulfing(data: pd.DataFrame) -> pd.DataFrame:
    """
    Detect Bullish and Bearish Engulfing patterns.
    
    Args:
        data: DataFrame with stock data
    
    Returns:
        DataFrame with 'Bullish_Engulfing' and 'Bearish_Engulfing' columns
    """
    prev_open = data['Open'].shift(1)
    prev_close = data['Close'].shift(1)
    prev_body = abs(prev_close - prev_open)
    
    current_body = abs(data['Close'] - data['Open'])
    current_is_bullish = data['Close'] > data['Open']
    prev_is_bearish = prev_close < prev_open
    
    # Bullish Engulfing
    bullish_engulfing = (
        prev_is_bearish &
        current_is_bullish &
        (data['Open'] < prev_close) &
        (data['Close'] > prev_open) &
        (current_body > prev_body)
    )
    
    # Bearish Engulfing
    prev_is_bullish = prev_close > prev_open
    current_is_bearish = data['Close'] < data['Open']
    
    bearish_engulfing = (
        prev_is_bullish &
        current_is_bearish &
        (data['Open'] > prev_close) &
        (data['Close'] < prev_open) &
        (current_body > prev_body)
    )
    
    result = pd.DataFrame({
        'Bullish_Engulfing': bullish_engulfing,
        'Bearish_Engulfing': bearish_engulfing
    }, index=data.index)
    
    return result


def detect_three_white_soldiers(data: pd.DataFrame) -> pd.Series:
    """
    Detect Three White Soldiers pattern (bullish reversal).
    
    Args:
        data: DataFrame with stock data
    
    Returns:
        Series with boolean values indicating the pattern
    """
    is_bullish = data['Close'] > data['Open']
    body_size = abs(data['Close'] - data['Open'])
    
    three_white = (
        is_bullish &
        is_bullish.shift(1) &
        is_bullish.shift(2) &
        (data['Close'] > data['Close'].shift(1)) &
        (data['Close'].shift(1) > data['Close'].shift(2)) &
        (body_size > body_size.shift(1) * 0.5) &
        (body_size.shift(1) > body_size.shift(2) * 0.5)
    )
    
    return three_white


def detect_three_black_crows(data: pd.DataFrame) -> pd.Series:
    """
    Detect Three Black Crows pattern (bearish reversal).
    
    Args:
        data: DataFrame with stock data
    
    Returns:
        Series with boolean values indicating the pattern
    """
    is_bearish = data['Close'] < data['Open']
    body_size = abs(data['Close'] - data['Open'])
    
    three_black = (
        is_bearish &
        is_bearish.shift(1) &
        is_bearish.shift(2) &
        (data['Close'] < data['Close'].shift(1)) &
        (data['Close'].shift(1) < data['Close'].shift(2)) &
        (body_size > body_size.shift(1) * 0.5) &
        (body_size.shift(1) > body_size.shift(2) * 0.5)
    )
    
    return three_black


def detect_all_patterns(data: pd.DataFrame) -> pd.DataFrame:
    """
    Detect all candlestick patterns in the data.
    
    Args:
        data: DataFrame with stock data
    
    Returns:
        DataFrame with pattern detection columns added
    """
    df = data.copy()
    
    # Individual patterns
    df['Doji'] = detect_doji(df)
    df['Hammer'] = detect_hammer(df)
    df['Shooting_Star'] = detect_shooting_star(df)
    df['Three_White_Soldiers'] = detect_three_white_soldiers(df)
    df['Three_Black_Crows'] = detect_three_black_crows(df)
    
    # Engulfing patterns
    engulfing = detect_engulfing(df)
    df['Bullish_Engulfing'] = engulfing['Bullish_Engulfing']
    df['Bearish_Engulfing'] = engulfing['Bearish_Engulfing']
    
    return df


def get_pattern_summary(data: pd.DataFrame) -> dict:
    """
    Get summary of detected patterns.
    
    Args:
        data: DataFrame with pattern columns
    
    Returns:
        Dictionary with pattern counts
    """
    pattern_columns = [
        'Doji', 'Hammer', 'Shooting_Star', 'Bullish_Engulfing',
        'Bearish_Engulfing', 'Three_White_Soldiers', 'Three_Black_Crows'
    ]
    
    summary = {}
    for pattern in pattern_columns:
        if pattern in data.columns:
            summary[pattern] = data[pattern].sum()
    
    return summary

