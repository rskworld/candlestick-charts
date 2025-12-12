"""
Backtesting Module
Simple backtesting framework for trading strategies

Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple


def simple_ma_strategy(data: pd.DataFrame, short_period: int = 20, 
                       long_period: int = 50) -> pd.DataFrame:
    """
    Simple Moving Average crossover strategy.
    
    Args:
        data: DataFrame with stock data
        short_period: Short MA period (default: 20)
        long_period: Long MA period (default: 50)
    
    Returns:
        DataFrame with signals and positions
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    df = data.copy()
    df['SMA_Short'] = df['Close'].rolling(window=short_period).mean()
    df['SMA_Long'] = df['Close'].rolling(window=long_period).mean()
    
    # Generate signals: 1 for buy, -1 for sell, 0 for hold
    df['Signal'] = 0
    df.loc[df['SMA_Short'] > df['SMA_Long'], 'Signal'] = 1
    df.loc[df['SMA_Short'] < df['SMA_Long'], 'Signal'] = -1
    
    # Generate positions (hold until opposite signal)
    df['Position'] = df['Signal'].replace(to_replace=0, method='ffill').fillna(0)
    
    return df


def rsi_strategy(data: pd.DataFrame, rsi_period: int = 14, 
                oversold: float = 30, overbought: float = 70) -> pd.DataFrame:
    """
    RSI-based trading strategy.
    
    Args:
        data: DataFrame with stock data
        rsi_period: RSI calculation period (default: 14)
        oversold: Oversold level (default: 30)
        overbought: Overbought level (default: 70)
    
    Returns:
        DataFrame with signals and positions
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    from src.technical_indicators import calculate_rsi
    
    df = data.copy()
    df['RSI'] = calculate_rsi(df, 'Close', rsi_period)
    
    # Generate signals
    df['Signal'] = 0
    df.loc[df['RSI'] < oversold, 'Signal'] = 1  # Buy when oversold
    df.loc[df['RSI'] > overbought, 'Signal'] = -1  # Sell when overbought
    
    # Generate positions
    df['Position'] = df['Signal'].replace(to_replace=0, method='ffill').fillna(0)
    
    return df


def macd_strategy(data: pd.DataFrame) -> pd.DataFrame:
    """
    MACD crossover strategy.
    
    Args:
        data: DataFrame with stock data
    
    Returns:
        DataFrame with signals and positions
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    from src.technical_indicators import calculate_macd
    
    df = data.copy()
    macd_data = calculate_macd(df)
    df['MACD'] = macd_data['MACD']
    df['Signal_Line'] = macd_data['Signal']
    
    # Generate signals: buy when MACD crosses above signal, sell when below
    df['Signal'] = 0
    df.loc[df['MACD'] > df['Signal_Line'], 'Signal'] = 1
    df.loc[df['MACD'] < df['Signal_Line'], 'Signal'] = -1
    
    # Detect crossovers
    df['Crossover'] = (df['Signal'] != df['Signal'].shift(1)) & (df['Signal'] != 0)
    df.loc[df['Crossover'] & (df['Signal'] == 1), 'Signal'] = 1
    df.loc[df['Crossover'] & (df['Signal'] == -1), 'Signal'] = -1
    df.loc[~df['Crossover'], 'Signal'] = 0
    
    # Generate positions
    df['Position'] = df['Signal'].replace(to_replace=0, method='ffill').fillna(0)
    
    return df


def backtest_strategy(data: pd.DataFrame, initial_capital: float = 10000,
                     commission: float = 0.001) -> Dict:
    """
    Backtest a trading strategy.
    
    Args:
        data: DataFrame with 'Close', 'Position' columns
        initial_capital: Starting capital (default: 10000)
        commission: Commission rate per trade (default: 0.001 = 0.1%)
    
    Returns:
        Dictionary with backtest results
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    if 'Position' not in data.columns:
        raise ValueError("DataFrame must have 'Position' column")
    
    df = data.copy()
    df['Position'] = df['Position'].fillna(0)
    
    # Calculate returns
    df['Returns'] = df['Close'].pct_change()
    df['Strategy_Returns'] = df['Returns'] * df['Position'].shift(1)
    
    # Calculate equity curve
    df['Equity'] = (1 + df['Strategy_Returns']).cumprod() * initial_capital
    
    # Calculate trades
    df['Position_Change'] = df['Position'].diff().abs()
    num_trades = df['Position_Change'].sum() / 2  # Each trade has entry and exit
    total_commission = num_trades * commission * initial_capital
    
    # Calculate metrics
    total_return = (df['Equity'].iloc[-1] - initial_capital) / initial_capital * 100
    final_equity = df['Equity'].iloc[-1] - total_commission
    
    # Calculate drawdown
    df['Peak'] = df['Equity'].expanding().max()
    df['Drawdown'] = (df['Equity'] - df['Peak']) / df['Peak'] * 100
    max_drawdown = df['Drawdown'].min()
    
    # Calculate Sharpe ratio (annualized)
    if df['Strategy_Returns'].std() > 0:
        sharpe_ratio = (df['Strategy_Returns'].mean() / df['Strategy_Returns'].std()) * np.sqrt(252)
    else:
        sharpe_ratio = 0
    
    # Win rate
    trades = df[df['Position_Change'] > 0].copy()
    if len(trades) > 1:
        profitable_trades = (df['Strategy_Returns'] > 0).sum()
        win_rate = (profitable_trades / len(df[df['Strategy_Returns'] != 0])) * 100 if len(df[df['Strategy_Returns'] != 0]) > 0 else 0
    else:
        win_rate = 0
    
    results = {
        'initial_capital': initial_capital,
        'final_equity': final_equity,
        'total_return': total_return,
        'max_drawdown': max_drawdown,
        'num_trades': int(num_trades),
        'total_commission': total_commission,
        'sharpe_ratio': sharpe_ratio,
        'win_rate': win_rate,
        'equity_curve': df['Equity'],
        'drawdown_curve': df['Drawdown']
    }
    
    return results


def compare_strategies(data: pd.DataFrame, strategies: List[str],
                      initial_capital: float = 10000) -> pd.DataFrame:
    """
    Compare multiple trading strategies.
    
    Args:
        data: DataFrame with stock data
        strategies: List of strategy names ('ma', 'rsi', 'macd')
        initial_capital: Starting capital
    
    Returns:
        DataFrame with comparison results
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    results = []
    
    for strategy in strategies:
        if strategy.lower() == 'ma':
            df = simple_ma_strategy(data)
        elif strategy.lower() == 'rsi':
            df = rsi_strategy(data)
        elif strategy.lower() == 'macd':
            df = macd_strategy(data)
        else:
            continue
        
        backtest_results = backtest_strategy(df, initial_capital)
        results.append({
            'Strategy': strategy.upper(),
            'Total Return (%)': backtest_results['total_return'],
            'Final Equity': backtest_results['final_equity'],
            'Max Drawdown (%)': backtest_results['max_drawdown'],
            'Num Trades': backtest_results['num_trades'],
            'Sharpe Ratio': backtest_results['sharpe_ratio'],
            'Win Rate (%)': backtest_results['win_rate']
        })
    
    return pd.DataFrame(results)

