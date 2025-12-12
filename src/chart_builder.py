"""
Chart Builder Module
Creates interactive candlestick charts with technical indicators using Plotly

Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277
"""

import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
from src.technical_indicators import add_all_indicators


def create_candlestick_chart(data: pd.DataFrame, ticker: str = 'STOCK', 
                             show_indicators: bool = True, 
                             show_volume: bool = True) -> go.Figure:
    """
    Create an interactive candlestick chart with technical indicators.
    
    Args:
        data: DataFrame with stock data (must have Open, High, Low, Close, Volume)
        ticker: Stock ticker symbol for title
        show_indicators: Whether to show technical indicators (default: True)
        show_volume: Whether to show volume subplot (default: True)
    
    Returns:
        Plotly Figure object
    """
    # Validate data
    if data.empty:
        raise ValueError("DataFrame is empty")
    
    required_cols = ['Open', 'High', 'Low', 'Close']
    missing_cols = [col for col in required_cols if col not in data.columns]
    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")
    
    # Add technical indicators if requested
    if show_indicators:
        data = add_all_indicators(data)
    
    # Determine subplot configuration
    if show_volume:
        rows = 3
        row_heights = [0.5, 0.25, 0.25]
        specs = [[{"secondary_y": False}], 
                 [{"secondary_y": False}],
                 [{"secondary_y": False}]]
    else:
        rows = 2
        row_heights = [0.6, 0.4]
        specs = [[{"secondary_y": False}], 
                 [{"secondary_y": False}]]
    
    # Create subplots
    fig = make_subplots(
        rows=rows, cols=1,
        shared_xaxes=True,
        vertical_spacing=0.03,
        row_heights=row_heights,
        specs=specs,
        subplot_titles=(
            f'{ticker} Stock Price',
            'RSI' if show_indicators else '',
            'Volume' if show_volume else ''
        )
    )
    
    # Main candlestick chart
    fig.add_trace(
        go.Candlestick(
            x=data.index,
            open=data['Open'],
            high=data['High'],
            low=data['Low'],
            close=data['Close'],
            name='Price',
            increasing_line_color='#26a69a',
            decreasing_line_color='#ef5350'
        ),
        row=1, col=1
    )
    
    # Add technical indicators if enabled
    if show_indicators:
        # Moving Averages
        if 'SMA20' in data.columns:
            fig.add_trace(
                go.Scatter(
                    x=data.index,
                    y=data['SMA20'],
                    mode='lines',
                    name='SMA 20',
                    line=dict(color='blue', width=1),
                    opacity=0.7
                ),
                row=1, col=1
            )
        
        if 'SMA50' in data.columns:
            fig.add_trace(
                go.Scatter(
                    x=data.index,
                    y=data['SMA50'],
                    mode='lines',
                    name='SMA 50',
                    line=dict(color='red', width=1),
                    opacity=0.7
                ),
                row=1, col=1
            )
        
        # Bollinger Bands
        if 'BB_Upper' in data.columns and 'BB_Lower' in data.columns:
            fig.add_trace(
                go.Scatter(
                    x=data.index,
                    y=data['BB_Upper'],
                    mode='lines',
                    name='BB Upper',
                    line=dict(color='gray', width=1, dash='dash'),
                    opacity=0.5,
                    showlegend=False
                ),
                row=1, col=1
            )
            
            fig.add_trace(
                go.Scatter(
                    x=data.index,
                    y=data['BB_Lower'],
                    mode='lines',
                    name='BB Lower',
                    line=dict(color='gray', width=1, dash='dash'),
                    opacity=0.5,
                    fill='tonexty',
                    fillcolor='rgba(128,128,128,0.1)',
                    showlegend=False
                ),
                row=1, col=1
            )
        
        # RSI subplot
        if 'RSI' in data.columns:
            fig.add_trace(
                go.Scatter(
                    x=data.index,
                    y=data['RSI'],
                    mode='lines',
                    name='RSI',
                    line=dict(color='purple', width=2)
                ),
                row=2, col=1
            )
            
            # Add RSI overbought/oversold lines
            fig.add_hline(y=70, line_dash="dash", line_color="red", 
                         opacity=0.5, row=2, col=1, annotation_text="Overbought (70)")
            fig.add_hline(y=30, line_dash="dash", line_color="green", 
                         opacity=0.5, row=2, col=1, annotation_text="Oversold (30)")
    
    # Volume subplot
    if show_volume and 'Volume' in data.columns:
        colors = ['red' if data['Close'].iloc[i] < data['Open'].iloc[i] else 'green' 
                 for i in range(len(data))]
        
        fig.add_trace(
            go.Bar(
                x=data.index,
                y=data['Volume'],
                name='Volume',
                marker_color=colors,
                opacity=0.6
            ),
            row=3 if show_indicators else 2, col=1
        )
        
        # Volume SMA if available
        if 'Volume_SMA' in data.columns:
            fig.add_trace(
                go.Scatter(
                    x=data.index,
                    y=data['Volume_SMA'],
                    mode='lines',
                    name='Volume SMA',
                    line=dict(color='orange', width=1),
                    opacity=0.7
                ),
                row=3 if show_indicators else 2, col=1
            )
    
    # Update layout
    fig.update_layout(
        title=f'{ticker} Stock Market Analysis - RSK World',
        xaxis_title='Date',
        yaxis_title='Price (USD)',
        template='plotly_dark',
        height=800,
        hovermode='x unified',
        showlegend=True,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    # Update x-axes
    fig.update_xaxes(
        rangeslider_visible=False,
        rangeselector=dict(
            buttons=list([
                dict(count=1, label="1M", step="month", stepmode="backward"),
                dict(count=3, label="3M", step="month", stepmode="backward"),
                dict(count=6, label="6M", step="month", stepmode="backward"),
                dict(count=1, label="YTD", step="year", stepmode="todate"),
                dict(step="all")
            ])
        )
    )
    
    # Update y-axis labels
    if show_indicators:
        fig.update_yaxes(title_text="Price", row=1, col=1)
        fig.update_yaxes(title_text="RSI", row=2, col=1, range=[0, 100])
    
    if show_volume:
        vol_row = 3 if show_indicators else 2
        fig.update_yaxes(title_text="Volume", row=vol_row, col=1)
    
    return fig


def create_macd_chart(data: pd.DataFrame, ticker: str = 'STOCK') -> go.Figure:
    """
    Create a separate MACD chart.
    
    Args:
        data: DataFrame with stock data
        ticker: Stock ticker symbol for title
    
    Returns:
        Plotly Figure object
    """
    from src.technical_indicators import calculate_macd
    
    macd_data = calculate_macd(data)
    
    fig = go.Figure()
    
    # MACD line
    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=macd_data['MACD'],
            mode='lines',
            name='MACD',
            line=dict(color='blue', width=2)
        )
    )
    
    # Signal line
    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=macd_data['Signal'],
            mode='lines',
            name='Signal',
            line=dict(color='red', width=2)
        )
    )
    
    # Histogram
    colors = ['green' if val >= 0 else 'red' for val in macd_data['Histogram']]
    fig.add_trace(
        go.Bar(
            x=data.index,
            y=macd_data['Histogram'],
            name='Histogram',
            marker_color=colors,
            opacity=0.6
        )
    )
    
    # Zero line
    fig.add_hline(y=0, line_dash="dash", line_color="gray", opacity=0.5)
    
    fig.update_layout(
        title=f'{ticker} MACD Indicator - RSK World',
        xaxis_title='Date',
        yaxis_title='MACD',
        template='plotly_dark',
        height=400,
        hovermode='x unified'
    )
    
    return fig

