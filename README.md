# Stock Market Candlestick Charts

<!--
    Project: Stock Market Candlestick Charts
    Author: RSK World
    Website: https://rskworld.in
    Email: help@rskworld.in
    Phone: +91 93305 39277
    Description: Interactive stock market candlestick charts with technical indicators using Plotly
-->

Interactive stock market candlestick charts with technical indicators using Plotly for financial data visualization.

## Features

### Core Features
- **Interactive candlestick charts** - Beautiful, interactive charts powered by Plotly
- **Technical indicators overlay** - Comprehensive set of indicators
- **Volume analysis** - Volume bars and analysis with SMA
- **Multiple timeframes** - Support for different time intervals
- **Real-time data updates** - Fetch live data using yfinance

### Technical Indicators
- **Moving Averages**: SMA (20, 50), EMA (12, 26)
- **Momentum Indicators**: RSI, Stochastic Oscillator, Williams %R
- **Trend Indicators**: MACD, ADX (+DI, -DI), ATR
- **Volume Indicators**: On-Balance Volume (OBV), Volume SMA
- **Volatility Indicators**: Bollinger Bands, ATR
- **Other**: Commodity Channel Index (CCI)

### Advanced Features
- **Pattern Recognition**: Detects candlestick patterns (Doji, Hammer, Shooting Star, Engulfing patterns, Three White Soldiers, Three Black Crows)
- **Statistical Analysis**: Volatility, Sharpe Ratio, Max Drawdown, Returns analysis
- **Export Functionality**: Export charts as HTML/PNG/PDF, export data as CSV/Excel, generate summary reports
- **Support & Resistance**: Automatic identification of support and resistance levels
- **Price Targets**: Fibonacci and Pivot-based price targets
- **Configuration System**: Centralized configuration for all settings
- **Backtesting**: Test trading strategies (MA crossover, RSI, MACD) with performance metrics
- **Alert System**: Automated alerts for RSI levels, price targets, volume spikes, and pattern detection
- **Portfolio Analysis**: Analyze multiple stocks with correlation, weights, and portfolio performance
- **Multiple Chart Types**: Line charts, area charts, heatmaps, distribution charts, box plots
- **Data Validation**: Validate and clean stock data automatically

## Technologies

- Python 3.7+
- Plotly - Interactive visualization
- Pandas - Data manipulation
- NumPy - Numerical computations
- yfinance - Stock data fetching
- Jupyter Notebook - Interactive development

## Installation

1. Clone or download this repository

2. Install required packages:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

1. Open `candlestick_charts.ipynb` in Jupyter Notebook
2. Run all cells to generate interactive candlestick charts
3. Customize the stock ticker and date range as needed

### Advanced Usage

1. Open `advanced_analysis.ipynb` for advanced features:
   - Pattern recognition
   - Multiple indicators
   - Statistical analysis
   - Export functionality

### Quick Start Script

```bash
python example.py
```

### Exporting Charts and Data

```python
from src.export_utils import export_chart_html, export_data_csv, export_summary_report

# Export chart as HTML
export_chart_html(fig, filename='my_chart.html')

# Export data as CSV
export_data_csv(data, filename='stock_data.csv')

# Generate summary report
export_summary_report(data, ticker='AAPL', filename='report.txt')
```

## Project Structure

```
candlestick-charts/
├── README.md
├── FEATURES.md                         # Complete features documentation
├── requirements.txt
├── .gitignore
├── example.py                          # Quick start Python script
├── candlestick_charts.ipynb            # Main analysis notebook
├── advanced_analysis.ipynb             # Advanced features notebook
├── features_demo.ipynb                 # Complete features demo (NEW)
├── src/
│   ├── __init__.py
│   ├── config.py                       # Configuration settings
│   ├── data_fetcher.py                 # Stock data fetching
│   ├── technical_indicators.py         # Technical indicators calculation
│   ├── pattern_recognition.py          # Candlestick pattern detection
│   ├── chart_builder.py                # Chart creation functions
│   ├── chart_types.py                  # Additional chart types (NEW)
│   ├── export_utils.py                 # Export functionality
│   ├── utils.py                        # Utility functions
│   ├── backtesting.py                  # Trading strategy backtesting (NEW)
│   ├── alerts.py                       # Alert system (NEW)
│   ├── portfolio.py                    # Portfolio analysis (NEW)
│   └── validation.py                   # Data validation (NEW)
└── exports/                            # Export directory (created automatically)
```

## Examples

### Basic Example

```python
from src.data_fetcher import fetch_stock_data
from src.chart_builder import create_candlestick_chart

# Fetch stock data
data = fetch_stock_data('AAPL', start_date='2024-01-01', end_date='2024-12-31')

# Create interactive chart
fig = create_candlestick_chart(data, ticker='AAPL')
fig.show()
```

### Advanced Example with Patterns

```python
from src.data_fetcher import fetch_stock_data
from src.technical_indicators import add_all_indicators
from src.pattern_recognition import detect_all_patterns, get_pattern_summary
from src.utils import get_statistics_summary

# Fetch and prepare data
data = fetch_stock_data('AAPL', start_date='2024-01-01', end_date='2024-12-31')
data_with_indicators = add_all_indicators(data)
data_complete = detect_all_patterns(data_with_indicators)

# Get pattern summary
patterns = get_pattern_summary(data_complete)
print(patterns)

# Get statistics
stats = get_statistics_summary(data)
print(stats)
```

## License

This project is provided as educational material.

## Contact

**RSK World**  
Website: https://rskworld.in  
Email: help@rskworld.in  
Phone: +91 93305 39277

