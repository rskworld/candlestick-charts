"""
Data Fetcher Module
Fetches stock market data using yfinance library

Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277
"""

import pandas as pd
import yfinance as yf
from datetime import datetime, timedelta


def fetch_stock_data(ticker: str, start_date: str = None, end_date: str = None, period: str = '1y') -> pd.DataFrame:
    """
    Fetch stock market data for a given ticker symbol.
    
    Args:
        ticker: Stock ticker symbol (e.g., 'AAPL', 'GOOGL', 'MSFT')
        start_date: Start date in 'YYYY-MM-DD' format (optional)
        end_date: End date in 'YYYY-MM-DD' format (optional)
        period: Period if dates not specified (default: '1y')
                Valid periods: 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max
    
    Returns:
        DataFrame with Open, High, Low, Close, Volume columns
    """
    try:
        stock = yf.Ticker(ticker)
        
        if start_date and end_date:
            data = stock.history(start=start_date, end=end_date)
        else:
            data = stock.history(period=period)
        
        # Check if data is empty
        if data.empty:
            print(f"Warning: No data returned for {ticker}")
            return pd.DataFrame()
        
        # Ensure proper column names
        if len(data.columns) > 0:
            data.columns = [col.replace(' ', '') for col in data.columns]
        
        # Validate required columns
        required_cols = ['Open', 'High', 'Low', 'Close', 'Volume']
        missing_cols = [col for col in required_cols if col not in data.columns]
        if missing_cols:
            print(f"Warning: Missing columns for {ticker}: {missing_cols}")
            return pd.DataFrame()
        
        # Reset index to make Date a column if needed
        if isinstance(data.index, pd.DatetimeIndex):
            data.index.name = 'Date'
        
        # Remove any rows with NaN in critical columns
        data = data.dropna(subset=['Open', 'High', 'Low', 'Close'])
        
        return data
    
    except Exception as e:
        print(f"Error fetching data for {ticker}: {str(e)}")
        return pd.DataFrame()


def get_stock_info(ticker: str) -> dict:
    """
    Get basic information about a stock.
    
    Args:
        ticker: Stock ticker symbol
    
    Returns:
        Dictionary with stock information
    """
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        return {
            'symbol': ticker,
            'name': info.get('longName', ticker),
            'sector': info.get('sector', 'N/A'),
            'industry': info.get('industry', 'N/A'),
            'market_cap': info.get('marketCap', 0),
            'currency': info.get('currency', 'USD')
        }
    except Exception as e:
        print(f"Error fetching info for {ticker}: {str(e)}")
        return {'symbol': ticker, 'name': ticker}

