"""
Example Script - Stock Market Candlestick Charts
Quick start script to generate candlestick charts

Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277
"""

# Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)

from src.data_fetcher import fetch_stock_data, get_stock_info
from src.chart_builder import create_candlestick_chart, create_macd_chart

# Configuration
TICKER = 'AAPL'  # Change to any stock symbol
START_DATE = '2023-01-01'
END_DATE = '2024-12-31'

def main():
    """Main function to generate candlestick charts"""
    print("=" * 60)
    print("Stock Market Candlestick Charts - RSK World")
    print("Website: https://rskworld.in")
    print("=" * 60)
    
    # Fetch stock data
    print(f"\nFetching data for {TICKER}...")
    stock_data = fetch_stock_data(TICKER, start_date=START_DATE, end_date=END_DATE)
    
    if stock_data.empty:
        print(f"Error: Could not fetch data for {TICKER}")
        return
    
    # Display stock info
    stock_info = get_stock_info(TICKER)
    print(f"\nStock: {stock_info.get('name', TICKER)}")
    print(f"Data Range: {stock_data.index[0]} to {stock_data.index[-1]}")
    print(f"Total Days: {len(stock_data)}")
    
    # Create main candlestick chart
    print("\nGenerating interactive candlestick chart...")
    fig = create_candlestick_chart(
        data=stock_data,
        ticker=TICKER,
        show_indicators=True,
        show_volume=True
    )
    fig.show()
    
    # Create MACD chart
    print("\nGenerating MACD chart...")
    macd_fig = create_macd_chart(stock_data, ticker=TICKER)
    macd_fig.show()
    
    print("\nCharts generated successfully!")
    print("\nContact: RSK World")
    print("Website: https://rskworld.in")
    print("Email: help@rskworld.in")
    print("Phone: +91 93305 39277")

if __name__ == "__main__":
    main()

