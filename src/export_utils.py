"""
Export Utilities Module
Functions for exporting charts and data

Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277
"""

import os
from datetime import datetime
import plotly.graph_objects as go
import pandas as pd


def export_chart_html(fig: go.Figure, filename: str = None, 
                     output_dir: str = 'exports') -> str:
    """
    Export Plotly chart as HTML file.
    
    Args:
        fig: Plotly Figure object
        filename: Output filename (optional, auto-generated if not provided)
        output_dir: Output directory (default: 'exports')
    
    Returns:
        Path to the exported file
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    if filename is None:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'chart_{timestamp}.html'
    
    if not filename.endswith('.html'):
        filename += '.html'
    
    filepath = os.path.join(output_dir, filename)
    fig.write_html(filepath)
    
    print(f"Chart exported to: {filepath}")
    return filepath


def export_chart_image(fig: go.Figure, filename: str = None,
                      output_dir: str = 'exports', 
                      format: str = 'png', width: int = 1920, 
                      height: int = 1080) -> str:
    """
    Export Plotly chart as image file.
    
    Args:
        fig: Plotly Figure object
        filename: Output filename (optional, auto-generated if not provided)
        output_dir: Output directory (default: 'exports')
        format: Image format - 'png', 'jpg', 'jpeg', 'webp', 'svg', 'pdf' (default: 'png')
        width: Image width in pixels (default: 1920)
        height: Image height in pixels (default: 1080)
    
    Returns:
        Path to the exported file
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    try:
        import kaleido
    except ImportError:
        print("Warning: kaleido package not found. Install it with: pip install kaleido")
        print("Falling back to HTML export...")
        return export_chart_html(fig, filename, output_dir)
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    if filename is None:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'chart_{timestamp}.{format}'
    
    if not filename.endswith(f'.{format}'):
        filename += f'.{format}'
    
    filepath = os.path.join(output_dir, filename)
    fig.write_image(filepath, width=width, height=height)
    
    print(f"Chart exported to: {filepath}")
    return filepath


def export_data_csv(data: pd.DataFrame, filename: str = None,
                   output_dir: str = 'exports') -> str:
    """
    Export DataFrame to CSV file.
    
    Args:
        data: DataFrame to export
        filename: Output filename (optional, auto-generated if not provided)
        output_dir: Output directory (default: 'exports')
    
    Returns:
        Path to the exported file
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    if filename is None:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'stock_data_{timestamp}.csv'
    
    if not filename.endswith('.csv'):
        filename += '.csv'
    
    filepath = os.path.join(output_dir, filename)
    data.to_csv(filepath)
    
    print(f"Data exported to: {filepath}")
    return filepath


def export_data_excel(data: pd.DataFrame, filename: str = None,
                     output_dir: str = 'exports', sheet_name: str = 'Stock Data') -> str:
    """
    Export DataFrame to Excel file.
    
    Args:
        data: DataFrame to export
        filename: Output filename (optional, auto-generated if not provided)
        output_dir: Output directory (default: 'exports')
        sheet_name: Excel sheet name (default: 'Stock Data')
    
    Returns:
        Path to the exported file
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    try:
        import openpyxl
    except ImportError:
        print("Warning: openpyxl package not found. Install it with: pip install openpyxl")
        print("Falling back to CSV export...")
        return export_data_csv(data, filename, output_dir)
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    if filename is None:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'stock_data_{timestamp}.xlsx'
    
    if not filename.endswith('.xlsx'):
        filename += '.xlsx'
    
    filepath = os.path.join(output_dir, filename)
    data.to_excel(filepath, sheet_name=sheet_name, index=True)
    
    print(f"Data exported to: {filepath}")
    return filepath


def export_summary_report(data: pd.DataFrame, ticker: str, 
                         filename: str = None, output_dir: str = 'exports') -> str:
    """
    Export a summary report of stock analysis.
    
    Args:
        data: DataFrame with stock data and indicators
        ticker: Stock ticker symbol
        filename: Output filename (optional)
        output_dir: Output directory (default: 'exports')
    
    Returns:
        Path to the exported file
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    if filename is None:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'report_{ticker}_{timestamp}.txt'
    
    filepath = os.path.join(output_dir, filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write("=" * 60 + "\n")
        f.write(f"Stock Analysis Report - {ticker}\n")
        f.write(f"Generated by RSK World (https://rskworld.in)\n")
        f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 60 + "\n\n")
        
        # Basic statistics
        latest = data.iloc[-1]
        f.write("CURRENT STATISTICS:\n")
        f.write("-" * 60 + "\n")
        f.write(f"Date: {latest.name}\n")
        f.write(f"Open: ${latest['Open']:.2f}\n")
        f.write(f"High: ${latest['High']:.2f}\n")
        f.write(f"Low: ${latest['Low']:.2f}\n")
        f.write(f"Close: ${latest['Close']:.2f}\n")
        f.write(f"Volume: {latest['Volume']:,.0f}\n\n")
        
        # Price statistics
        f.write("PRICE STATISTICS:\n")
        f.write("-" * 60 + "\n")
        f.write(f"Highest: ${data['High'].max():.2f}\n")
        f.write(f"Lowest: ${data['Low'].min():.2f}\n")
        f.write(f"Average Close: ${data['Close'].mean():.2f}\n")
        f.write(f"Current vs Average: {((latest['Close'] / data['Close'].mean() - 1) * 100):.2f}%\n\n")
        
        # Technical indicators
        indicator_cols = ['SMA20', 'SMA50', 'RSI', 'MACD', 'ATR', 'ADX']
        available_indicators = [col for col in indicator_cols if col in data.columns]
        
        if available_indicators:
            f.write("TECHNICAL INDICATORS:\n")
            f.write("-" * 60 + "\n")
            for indicator in available_indicators:
                if pd.notna(latest[indicator]):
                    f.write(f"{indicator}: {latest[indicator]:.2f}\n")
            f.write("\n")
        
        # Pattern summary
        pattern_cols = [col for col in data.columns if any(p in col for p in 
                       ['Doji', 'Hammer', 'Engulfing', 'Soldiers', 'Crows', 'Star'])]
        if pattern_cols:
            f.write("DETECTED PATTERNS:\n")
            f.write("-" * 60 + "\n")
            for pattern in pattern_cols:
                count = data[pattern].sum()
                if count > 0:
                    f.write(f"{pattern}: {count} occurrence(s)\n")
            f.write("\n")
        
        f.write("=" * 60 + "\n")
        f.write("Report generated by RSK World\n")
        f.write("Website: https://rskworld.in\n")
        f.write("Email: help@rskworld.in\n")
        f.write("Phone: +91 93305 39277\n")
    
    print(f"Report exported to: {filepath}")
    return filepath

