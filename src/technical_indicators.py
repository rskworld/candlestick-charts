"""
Technical Indicators Module
Calculates various technical indicators for stock analysis

Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277
"""

import pandas as pd
import numpy as np


def calculate_sma(data: pd.DataFrame, column: str = 'Close', window: int = 20) -> pd.Series:
    """
    Calculate Simple Moving Average (SMA).
    
    Args:
        data: DataFrame with stock data
        column: Column name to calculate SMA on (default: 'Close')
        window: Number of periods for moving average (default: 20)
    
    Returns:
        Series with SMA values
    """
    return data[column].rolling(window=window).mean()


def calculate_ema(data: pd.DataFrame, column: str = 'Close', window: int = 20) -> pd.Series:
    """
    Calculate Exponential Moving Average (EMA).
    
    Args:
        data: DataFrame with stock data
        column: Column name to calculate EMA on (default: 'Close')
        window: Number of periods for moving average (default: 20)
    
    Returns:
        Series with EMA values
    """
    return data[column].ewm(span=window, adjust=False).mean()


def calculate_rsi(data: pd.DataFrame, column: str = 'Close', period: int = 14) -> pd.Series:
    """
    Calculate Relative Strength Index (RSI).
    
    Args:
        data: DataFrame with stock data
        column: Column name to calculate RSI on (default: 'Close')
        period: Number of periods for RSI calculation (default: 14)
    
    Returns:
        Series with RSI values (0-100)
    """
    delta = data[column].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    
    return rsi


def calculate_macd(data: pd.DataFrame, column: str = 'Close', 
                   fast: int = 12, slow: int = 26, signal: int = 9) -> pd.DataFrame:
    """
    Calculate MACD (Moving Average Convergence Divergence).
    
    Args:
        data: DataFrame with stock data
        column: Column name to calculate MACD on (default: 'Close')
        fast: Fast EMA period (default: 12)
        slow: Slow EMA period (default: 26)
        signal: Signal line EMA period (default: 9)
    
    Returns:
        DataFrame with MACD, Signal, and Histogram columns
    """
    exp1 = data[column].ewm(span=fast, adjust=False).mean()
    exp2 = data[column].ewm(span=slow, adjust=False).mean()
    
    macd = exp1 - exp2
    signal_line = macd.ewm(span=signal, adjust=False).mean()
    histogram = macd - signal_line
    
    result = pd.DataFrame({
        'MACD': macd,
        'Signal': signal_line,
        'Histogram': histogram
    })
    
    return result


def calculate_bollinger_bands(data: pd.DataFrame, column: str = 'Close', 
                              window: int = 20, num_std: float = 2) -> pd.DataFrame:
    """
    Calculate Bollinger Bands.
    
    Args:
        data: DataFrame with stock data
        column: Column name to calculate bands on (default: 'Close')
        window: Number of periods for moving average (default: 20)
        num_std: Number of standard deviations (default: 2)
    
    Returns:
        DataFrame with Upper, Middle, Lower band columns
    """
    sma = data[column].rolling(window=window).mean()
    std = data[column].rolling(window=window).std()
    
    upper_band = sma + (std * num_std)
    lower_band = sma - (std * num_std)
    
    result = pd.DataFrame({
        'Upper': upper_band,
        'Middle': sma,
        'Lower': lower_band
    })
    
    return result


def calculate_volume_sma(data: pd.DataFrame, window: int = 20) -> pd.Series:
    """
    Calculate Volume Simple Moving Average.
    
    Args:
        data: DataFrame with stock data
        window: Number of periods for moving average (default: 20)
    
    Returns:
        Series with Volume SMA values
    """
    return data['Volume'].rolling(window=window).mean()


def calculate_stochastic(data: pd.DataFrame, period: int = 14, 
                        smooth_k: int = 3, smooth_d: int = 3) -> pd.DataFrame:
    """
    Calculate Stochastic Oscillator (%K and %D).
    
    Args:
        data: DataFrame with stock data
        period: Lookback period (default: 14)
        smooth_k: Smoothing period for %K (default: 3)
        smooth_d: Smoothing period for %D (default: 3)
    
    Returns:
        DataFrame with %K and %D columns
    """
    low_min = data['Low'].rolling(window=period).min()
    high_max = data['High'].rolling(window=period).max()
    
    k_percent = 100 * ((data['Close'] - low_min) / (high_max - low_min))
    k_smooth = k_percent.rolling(window=smooth_k).mean()
    d_smooth = k_smooth.rolling(window=smooth_d).mean()
    
    result = pd.DataFrame({
        '%K': k_smooth,
        '%D': d_smooth
    })
    
    return result


def calculate_atr(data: pd.DataFrame, period: int = 14) -> pd.Series:
    """
    Calculate Average True Range (ATR).
    
    Args:
        data: DataFrame with stock data
        period: Number of periods (default: 14)
    
    Returns:
        Series with ATR values
    """
    high_low = data['High'] - data['Low']
    high_close = np.abs(data['High'] - data['Close'].shift())
    low_close = np.abs(data['Low'] - data['Close'].shift())
    
    ranges = pd.concat([high_low, high_close, low_close], axis=1)
    true_range = np.max(ranges, axis=1)
    
    atr = true_range.rolling(period).mean()
    
    return atr


def calculate_williams_r(data: pd.DataFrame, period: int = 14) -> pd.Series:
    """
    Calculate Williams %R (Williams Percent Range).
    
    Args:
        data: DataFrame with stock data
        period: Lookback period (default: 14)
    
    Returns:
        Series with Williams %R values (-100 to 0)
    """
    high_max = data['High'].rolling(window=period).max()
    low_min = data['Low'].rolling(window=period).min()
    
    williams_r = -100 * ((high_max - data['Close']) / (high_max - low_min))
    
    return williams_r


def calculate_adx(data: pd.DataFrame, period: int = 14) -> pd.DataFrame:
    """
    Calculate Average Directional Index (ADX).
    
    Args:
        data: DataFrame with stock data
        period: Number of periods (default: 14)
    
    Returns:
        DataFrame with ADX, +DI, and -DI columns
    """
    # Calculate True Range
    high_low = data['High'] - data['Low']
    high_close = np.abs(data['High'] - data['Close'].shift())
    low_close = np.abs(data['Low'] - data['Close'].shift())
    
    tr = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
    atr = tr.rolling(period).mean()
    
    # Calculate Directional Movement
    plus_dm = np.where(
        (data['High'] - data['High'].shift() > data['Low'].shift() - data['Low']) & 
        (data['High'] - data['High'].shift() > 0),
        data['High'] - data['High'].shift(),
        0
    )
    plus_dm = pd.Series(plus_dm, index=data.index)
    
    minus_dm = np.where(
        (data['Low'].shift() - data['Low'] > data['High'] - data['High'].shift()) & 
        (data['Low'].shift() - data['Low'] > 0),
        data['Low'].shift() - data['Low'],
        0
    )
    minus_dm = pd.Series(minus_dm, index=data.index)
    
    # Smooth the DMs
    plus_dm_smooth = plus_dm.rolling(period).mean()
    minus_dm_smooth = minus_dm.rolling(period).mean()
    
    # Calculate +DI and -DI
    plus_di = 100 * (plus_dm_smooth / atr)
    minus_di = 100 * (minus_dm_smooth / atr)
    
    # Calculate DX and ADX
    dx = 100 * np.abs(plus_di - minus_di) / (plus_di + minus_di)
    adx = dx.rolling(period).mean()
    
    result = pd.DataFrame({
        'ADX': adx,
        '+DI': plus_di,
        '-DI': minus_di
    })
    
    return result


def calculate_obv(data: pd.DataFrame) -> pd.Series:
    """
    Calculate On-Balance Volume (OBV).
    
    Args:
        data: DataFrame with stock data
    
    Returns:
        Series with OBV values
    """
    obv = (np.sign(data['Close'].diff()) * data['Volume']).fillna(0).cumsum()
    return obv


def calculate_cci(data: pd.DataFrame, period: int = 20) -> pd.Series:
    """
    Calculate Commodity Channel Index (CCI).
    
    Args:
        data: DataFrame with stock data
        period: Number of periods (default: 20)
    
    Returns:
        Series with CCI values
    """
    tp = (data['High'] + data['Low'] + data['Close']) / 3
    sma = tp.rolling(period).mean()
    mad = tp.rolling(period).apply(lambda x: np.abs(x - x.mean()).mean())
    
    cci = (tp - sma) / (0.015 * mad)
    
    return cci


def add_all_indicators(data: pd.DataFrame) -> pd.DataFrame:
    """
    Add all technical indicators to the DataFrame.
    
    Args:
        data: DataFrame with stock data
    
    Returns:
        DataFrame with all indicators added
    """
    df = data.copy()
    
    # Moving Averages
    df['SMA20'] = calculate_sma(df, 'Close', 20)
    df['SMA50'] = calculate_sma(df, 'Close', 50)
    df['EMA12'] = calculate_ema(df, 'Close', 12)
    df['EMA26'] = calculate_ema(df, 'Close', 26)
    
    # RSI
    df['RSI'] = calculate_rsi(df, 'Close', 14)
    
    # MACD
    macd_data = calculate_macd(df, 'Close')
    df['MACD'] = macd_data['MACD']
    df['MACD_Signal'] = macd_data['Signal']
    df['MACD_Histogram'] = macd_data['Histogram']
    
    # Bollinger Bands
    bb_data = calculate_bollinger_bands(df, 'Close')
    df['BB_Upper'] = bb_data['Upper']
    df['BB_Middle'] = bb_data['Middle']
    df['BB_Lower'] = bb_data['Lower']
    
    # Volume SMA
    df['Volume_SMA'] = calculate_volume_sma(df, 20)
    
    # Stochastic Oscillator
    stoch_data = calculate_stochastic(df)
    df['Stoch_%K'] = stoch_data['%K']
    df['Stoch_%D'] = stoch_data['%D']
    
    # ATR
    df['ATR'] = calculate_atr(df, 14)
    
    # Williams %R
    df['Williams_%R'] = calculate_williams_r(df, 14)
    
    # ADX
    adx_data = calculate_adx(df, 14)
    df['ADX'] = adx_data['ADX']
    df['+DI'] = adx_data['+DI']
    df['-DI'] = adx_data['-DI']
    
    # OBV
    df['OBV'] = calculate_obv(df)
    
    # CCI
    df['CCI'] = calculate_cci(df, 20)
    
    return df

