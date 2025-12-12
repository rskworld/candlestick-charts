"""
Configuration Module
Default settings and configuration for the application

Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277
"""

# Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)

# Default chart settings
DEFAULT_CHART_TEMPLATE = 'plotly_dark'
DEFAULT_CHART_HEIGHT = 800
DEFAULT_CHART_WIDTH = None  # Auto

# Default indicator periods
DEFAULT_SMA_PERIODS = [20, 50]
DEFAULT_EMA_PERIODS = [12, 26]
DEFAULT_RSI_PERIOD = 14
DEFAULT_MACD_FAST = 12
DEFAULT_MACD_SLOW = 26
DEFAULT_MACD_SIGNAL = 9
DEFAULT_BOLLINGER_PERIOD = 20
DEFAULT_BOLLINGER_STD = 2
DEFAULT_STOCHASTIC_PERIOD = 14
DEFAULT_ATR_PERIOD = 14
DEFAULT_WILLIAMS_R_PERIOD = 14
DEFAULT_ADX_PERIOD = 14
DEFAULT_CCI_PERIOD = 20

# Default colors
COLOR_BULLISH = '#26a69a'  # Green
COLOR_BEARISH = '#ef5350'  # Red
COLOR_SMA_20 = '#2196F3'   # Blue
COLOR_SMA_50 = '#F44336'   # Red
COLOR_EMA_12 = '#4CAF50'   # Green
COLOR_EMA_26 = '#FF9800'   # Orange
COLOR_RSI = '#9C27B0'      # Purple
COLOR_MACD = '#2196F3'     # Blue
COLOR_MACD_SIGNAL = '#FF9800'  # Orange
COLOR_BB_UPPER = '#757575'  # Gray
COLOR_BB_LOWER = '#757575'  # Gray

# RSI levels
RSI_OVERSOLD = 30
RSI_OVERBOUGHT = 70

# Stochastic levels
STOCH_OVERSOLD = 20
STOCH_OVERBOUGHT = 80

# Williams %R levels
WILLIAMS_R_OVERSOLD = -80
WILLIAMS_R_OVERBOUGHT = -20

# CCI levels
CCI_OVERSOLD = -100
CCI_OVERBOUGHT = 100

# Export settings
DEFAULT_EXPORT_DIR = 'exports'
DEFAULT_IMAGE_FORMAT = 'png'
DEFAULT_IMAGE_WIDTH = 1920
DEFAULT_IMAGE_HEIGHT = 1080

# Data fetch settings
DEFAULT_PERIOD = '1y'  # 1 day, 5 days, 1 month, 3 months, 6 months, 1 year, 2 years, 5 years, 10 years, ytd, max
DEFAULT_INTERVAL = '1d'  # 1m, 2m, 5m, 15m, 30m, 60m, 90m, 1h, 1d, 5d, 1wk, 1mo, 3mo

# Supported timeframes
SUPPORTED_PERIODS = ['1d', '5d', '1mo', '3mo', '6mo', '1y', '2y', '5y', '10y', 'ytd', 'max']
SUPPORTED_INTERVALS = ['1m', '2m', '5m', '15m', '30m', '60m', '90m', '1h', '1d', '5d', '1wk', '1mo', '3mo']

# Popular stock tickers for examples
POPULAR_TICKERS = [
    'AAPL',  # Apple
    'GOOGL', # Google
    'MSFT',  # Microsoft
    'AMZN',  # Amazon
    'TSLA',  # Tesla
    'META',  # Meta (Facebook)
    'NVDA',  # NVIDIA
    'JPM',   # JPMorgan Chase
    'V',     # Visa
    'JNJ',   # Johnson & Johnson
]

# Pattern recognition settings
DOJI_THRESHOLD = 0.1  # Maximum body size relative to range
HAMMER_LOWER_SHADOW_RATIO = 2.0
SHOOTING_STAR_UPPER_SHADOW_RATIO = 2.0

# Author information
AUTHOR_NAME = "RSK World"
AUTHOR_WEBSITE = "https://rskworld.in"
AUTHOR_EMAIL = "help@rskworld.in"
AUTHOR_PHONE = "+91 93305 39277"

