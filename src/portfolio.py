"""
Portfolio Analysis Module
Analyze multiple stocks in a portfolio

Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277
"""

import pandas as pd
import numpy as np
from typing import Dict, List
from src.data_fetcher import fetch_stock_data
from src.technical_indicators import add_all_indicators


class Portfolio:
    """Portfolio class for managing multiple stocks."""
    
    def __init__(self, holdings: Dict[str, float]):
        """
        Initialize portfolio with holdings.
        
        Args:
            holdings: Dictionary with ticker as key and quantity/weight as value
                     Example: {'AAPL': 10, 'GOOGL': 5} or {'AAPL': 0.4, 'GOOGL': 0.6}
        """
        # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
        self.holdings = holdings
        self.is_weights = self._check_if_weights(holdings)
        self.data = {}
    
    def _check_if_weights(self, holdings: Dict[str, float]) -> bool:
        """Check if holdings are weights (sum to 1) or quantities."""
        total = sum(holdings.values())
        return abs(total - 1.0) < 0.01
    
    def fetch_data(self, start_date: str = None, end_date: str = None, 
                   period: str = '1y'):
        """
        Fetch data for all stocks in portfolio.
        
        Args:
            start_date: Start date (optional)
            end_date: End date (optional)
            period: Period if dates not specified
        """
        # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
        for ticker in self.holdings.keys():
            print(f"Fetching data for {ticker}...")
            data = fetch_stock_data(ticker, start_date, end_date, period)
            if not data.empty:
                self.data[ticker] = data
    
    def calculate_returns(self) -> pd.DataFrame:
        """
        Calculate returns for each stock in portfolio.
        
        Returns:
            DataFrame with returns for each stock
        """
        # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
        returns_dict = {}
        
        for ticker, data in self.data.items():
            returns_dict[ticker] = data['Close'].pct_change()
        
        returns_df = pd.DataFrame(returns_dict)
        returns_df.index = self.data[list(self.data.keys())[0]].index
        
        return returns_df
    
    def calculate_portfolio_returns(self, initial_capital: float = 10000) -> pd.DataFrame:
        """
        Calculate weighted portfolio returns.
        
        Args:
            initial_capital: Initial capital for quantity-based portfolios
        
        Returns:
            DataFrame with portfolio returns and equity curve
        """
        # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
        returns_df = self.calculate_returns()
        
        # Calculate weights
        if self.is_weights:
            weights = pd.Series(self.holdings)
        else:
            # Calculate weights from quantities and prices
            weights_dict = {}
            for ticker, qty in self.holdings.items():
                if ticker in self.data:
                    latest_price = self.data[ticker]['Close'].iloc[-1]
                    weights_dict[ticker] = qty * latest_price
            total_value = sum(weights_dict.values())
            if total_value > 0:
                weights = pd.Series({k: v/total_value for k, v in weights_dict.items()})
            else:
                weights = pd.Series(self.holdings) / sum(self.holdings.values())
        
        # Calculate weighted returns
        portfolio_returns = (returns_df * weights).sum(axis=1)
        
        # Calculate equity curve
        equity_curve = (1 + portfolio_returns).cumprod() * initial_capital
        
        result = pd.DataFrame({
            'Portfolio_Returns': portfolio_returns,
            'Equity': equity_curve
        })
        
        return result
    
    def get_portfolio_summary(self, initial_capital: float = 10000) -> Dict:
        """
        Get portfolio performance summary.
        
        Args:
            initial_capital: Initial capital
        
        Returns:
            Dictionary with portfolio statistics
        """
        # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
        portfolio_df = self.calculate_portfolio_returns(initial_capital)
        
        total_return = (portfolio_df['Equity'].iloc[-1] - initial_capital) / initial_capital * 100
        volatility = portfolio_df['Portfolio_Returns'].std() * np.sqrt(252) * 100
        
        # Sharpe ratio
        if portfolio_df['Portfolio_Returns'].std() > 0:
            sharpe = (portfolio_df['Portfolio_Returns'].mean() / portfolio_df['Portfolio_Returns'].std()) * np.sqrt(252)
        else:
            sharpe = 0
        
        # Max drawdown
        peak = portfolio_df['Equity'].expanding().max()
        drawdown = (portfolio_df['Equity'] - peak) / peak * 100
        max_drawdown = drawdown.min()
        
        summary = {
            'initial_capital': initial_capital,
            'final_value': portfolio_df['Equity'].iloc[-1],
            'total_return': total_return,
            'annual_volatility': volatility,
            'sharpe_ratio': sharpe,
            'max_drawdown': max_drawdown,
            'num_holdings': len(self.holdings)
        }
        
        return summary
    
    def get_correlation_matrix(self) -> pd.DataFrame:
        """
        Calculate correlation matrix between stocks.
        
        Returns:
            DataFrame with correlation matrix
        """
        # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
        returns_df = self.calculate_returns()
        return returns_df.corr()
    
    def compare_holdings(self) -> pd.DataFrame:
        """
        Compare performance of individual holdings.
        
        Returns:
            DataFrame with comparison of each holding
        """
        # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
        comparison = []
        
        for ticker, data in self.data.items():
            if len(data) > 1:
                total_return = ((data['Close'].iloc[-1] / data['Close'].iloc[0]) - 1) * 100
                volatility = data['Close'].pct_change().std() * np.sqrt(252) * 100
                current_price = data['Close'].iloc[-1]
                
                comparison.append({
                    'Ticker': ticker,
                    'Current_Price': current_price,
                    'Total_Return_%': total_return,
                    'Volatility_%': volatility,
                    'Weight': self.holdings.get(ticker, 0)
                })
        
        return pd.DataFrame(comparison)

