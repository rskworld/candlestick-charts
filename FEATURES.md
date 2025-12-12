# Features Documentation

<!--
    Project: Stock Market Candlestick Charts - Features Documentation
    Author: RSK World
    Website: https://rskworld.in
    Email: help@rskworld.in
    Phone: +91 93305 39277
-->

## Complete Feature List

### 📊 Core Chart Features
- ✅ Interactive candlestick charts with Plotly
- ✅ Multiple subplot layouts
- ✅ Customizable themes (dark/light)
- ✅ Zoom, pan, and hover tooltips
- ✅ Date range selector
- ✅ Responsive design

### 📈 Technical Indicators

#### Moving Averages
- Simple Moving Average (SMA) - 20, 50 periods
- Exponential Moving Average (EMA) - 12, 26 periods

#### Momentum Indicators
- Relative Strength Index (RSI) - 14 period
- Stochastic Oscillator (%K, %D) - 14 period
- Williams %R - 14 period
- Commodity Channel Index (CCI) - 20 period

#### Trend Indicators
- MACD (Moving Average Convergence Divergence)
  - MACD line
  - Signal line
  - Histogram
- ADX (Average Directional Index)
  - +DI (Positive Directional Indicator)
  - -DI (Negative Directional Indicator)
- Average True Range (ATR) - 14 period

#### Volatility Indicators
- Bollinger Bands (Upper, Middle, Lower) - 20 period, 2 std dev

#### Volume Indicators
- On-Balance Volume (OBV)
- Volume Simple Moving Average

### 🔍 Pattern Recognition

#### Single Candlestick Patterns
- Doji
- Hammer
- Shooting Star

#### Multi-Candlestick Patterns
- Bullish Engulfing
- Bearish Engulfing
- Three White Soldiers
- Three Black Crows

### 📊 Statistical Analysis

#### Returns Analysis
- Simple returns
- Logarithmic returns
- Total return percentage
- Average daily return

#### Risk Metrics
- Volatility (standard deviation of returns)
- 30-day rolling volatility
- Maximum drawdown
- Drawdown date tracking
- Sharpe Ratio calculation

#### Price Statistics
- 52-week high/low
- Current vs average price
- Price change percentage
- Support and resistance levels

#### Volume Statistics
- Average volume
- Current volume
- Volume ratio
- Volume trend analysis

### 💾 Export Functionality

#### Chart Export
- HTML export (interactive charts)
- PNG export (static images)
- PDF export (reports)
- Custom dimensions support

#### Data Export
- CSV export
- Excel export (.xlsx)
- Custom sheet naming

#### Report Generation
- Summary text reports
- Statistics compilation
- Pattern occurrence reports
- Technical indicator values

### ⚙️ Configuration & Utilities

#### Configuration Module
- Centralized settings
- Default indicator periods
- Color scheme customization
- RSI/Stochastic/Williams %R levels
- Export settings
- Popular ticker list

#### Utility Functions
- Date range filtering
- Currency formatting
- Percentage formatting
- Support/resistance calculation
- Price target calculation (Fibonacci, Pivot)

### 📚 Notebooks

#### Main Notebook (`candlestick_charts.ipynb`)
- Basic candlestick charts
- Standard indicators
- Volume analysis
- Multi-stock comparison
- MACD detailed chart

#### Advanced Notebook (`advanced_analysis.ipynb`)
- Pattern recognition
- Advanced indicators
- Statistical analysis
- Export examples
- Comprehensive charts

### 🔧 Modules

1. **data_fetcher.py** - Stock data fetching using yfinance
2. **technical_indicators.py** - All technical indicator calculations
3. **pattern_recognition.py** - Candlestick pattern detection
4. **chart_builder.py** - Chart creation and customization
5. **export_utils.py** - Export functionality
6. **utils.py** - Helper functions and utilities
7. **config.py** - Configuration and settings

### 📦 Dependencies

- `plotly` - Interactive charts
- `pandas` - Data manipulation
- `numpy` - Numerical computations
- `yfinance` - Stock data fetching
- `jupyter` - Notebook environment
- `kaleido` - Image export (optional)
- `openpyxl` - Excel export (optional)

## Usage Examples

### Quick Start
```python
from src.data_fetcher import fetch_stock_data
from src.chart_builder import create_candlestick_chart

data = fetch_stock_data('AAPL', start_date='2024-01-01', end_date='2024-12-31')
fig = create_candlestick_chart(data, ticker='AAPL')
fig.show()
```

### Pattern Detection
```python
from src.pattern_recognition import detect_all_patterns, get_pattern_summary

data_with_patterns = detect_all_patterns(data)
summary = get_pattern_summary(data_with_patterns)
print(summary)
```

### Export Charts
```python
from src.export_utils import export_chart_html, export_chart_image

export_chart_html(fig, filename='chart.html')
export_chart_image(fig, filename='chart.png')
```

### Statistical Analysis
```python
from src.utils import get_statistics_summary, calculate_volatility

stats = get_statistics_summary(data)
volatility = calculate_volatility(data, window=30)
```

## Contact

**RSK World**  
Website: https://rskworld.in  
Email: help@rskworld.in  
Phone: +91 93305 39277

