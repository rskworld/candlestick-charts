"""
Chart Types Module
Additional chart types and visualizations

Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277
"""

import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np


def create_line_chart(data: pd.DataFrame, ticker: str = 'STOCK',
                     columns: list = None, title: str = None) -> go.Figure:
    """
    Create a simple line chart.
    
    Args:
        data: DataFrame with stock data
        ticker: Stock ticker symbol
        columns: List of columns to plot (default: ['Close'])
        title: Chart title (optional)
    
    Returns:
        Plotly Figure object
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    if columns is None:
        columns = ['Close']
    
    fig = go.Figure()
    
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
    
    for i, col in enumerate(columns):
        if col in data.columns:
            fig.add_trace(
                go.Scatter(
                    x=data.index,
                    y=data[col],
                    mode='lines',
                    name=col,
                    line=dict(color=colors[i % len(colors)], width=2)
                )
            )
    
    fig.update_layout(
        title=title or f'{ticker} Line Chart - RSK World',
        xaxis_title='Date',
        yaxis_title='Price',
        template='plotly_dark',
        height=600,
        hovermode='x unified'
    )
    
    return fig


def create_area_chart(data: pd.DataFrame, ticker: str = 'STOCK',
                     column: str = 'Close', title: str = None) -> go.Figure:
    """
    Create an area chart.
    
    Args:
        data: DataFrame with stock data
        ticker: Stock ticker symbol
        column: Column to plot (default: 'Close')
        title: Chart title (optional)
    
    Returns:
        Plotly Figure object
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    fig = go.Figure()
    
    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data[column],
            mode='lines',
            fill='tozeroy',
            name=column,
            line=dict(color='#1f77b4', width=2)
        )
    )
    
    fig.update_layout(
        title=title or f'{ticker} Area Chart - RSK World',
        xaxis_title='Date',
        yaxis_title='Price',
        template='plotly_dark',
        height=600,
        hovermode='x unified'
    )
    
    return fig


def create_heatmap(data: pd.DataFrame, title: str = None) -> go.Figure:
    """
    Create a correlation heatmap.
    
    Args:
        data: DataFrame with numeric columns
        title: Chart title (optional)
    
    Returns:
        Plotly Figure object
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    corr_matrix = data.corr()
    
    fig = go.Figure(data=go.Heatmap(
        z=corr_matrix.values,
        x=corr_matrix.columns,
        y=corr_matrix.columns,
        colorscale='RdYlBu',
        text=corr_matrix.values,
        texttemplate='%{text:.2f}',
        textfont={"size": 10},
        colorbar=dict(title="Correlation")
    ))
    
    fig.update_layout(
        title=title or 'Correlation Heatmap - RSK World',
        template='plotly_dark',
        height=600,
        width=800
    )
    
    return fig


def create_box_plot(data: pd.DataFrame, ticker: str = 'STOCK',
                   column: str = 'Close', title: str = None) -> go.Figure:
    """
    Create a box plot for price distribution.
    
    Args:
        data: DataFrame with stock data
        ticker: Stock ticker symbol
        column: Column to plot (default: 'Close')
        title: Chart title (optional)
    
    Returns:
        Plotly Figure object
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    fig = go.Figure()
    
    fig.add_trace(
        go.Box(
            y=data[column],
            name=column,
            boxmean='sd'
        )
    )
    
    fig.update_layout(
        title=title or f'{ticker} Price Distribution - RSK World',
        yaxis_title='Price',
        template='plotly_dark',
        height=600
    )
    
    return fig


def create_distribution_chart(data: pd.DataFrame, ticker: str = 'STOCK',
                            column: str = 'Close', title: str = None) -> go.Figure:
    """
    Create a histogram for price distribution.
    
    Args:
        data: DataFrame with stock data
        ticker: Stock ticker symbol
        column: Column to plot (default: 'Close')
        title: Chart title (optional)
    
    Returns:
        Plotly Figure object
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    fig = go.Figure()
    
    fig.add_trace(
        go.Histogram(
            x=data[column],
            nbinsx=50,
            name=column,
            marker_color='#1f77b4',
            opacity=0.7
        )
    )
    
    # Add mean and median lines
    mean_val = data[column].mean()
    median_val = data[column].median()
    
    fig.add_vline(x=mean_val, line_dash="dash", line_color="red", 
                 annotation_text=f"Mean: ${mean_val:.2f}")
    fig.add_vline(x=median_val, line_dash="dash", line_color="green",
                 annotation_text=f"Median: ${median_val:.2f}")
    
    fig.update_layout(
        title=title or f'{ticker} Price Distribution - RSK World',
        xaxis_title='Price',
        yaxis_title='Frequency',
        template='plotly_dark',
        height=600
    )
    
    return fig


def create_multi_timeframe_chart(data_dict: Dict[str, pd.DataFrame],
                                 ticker: str = 'STOCK') -> go.Figure:
    """
    Create a multi-timeframe comparison chart.
    
    Args:
        data_dict: Dictionary with timeframe as key and DataFrame as value
                   Example: {'Daily': daily_data, 'Weekly': weekly_data}
        ticker: Stock ticker symbol
    
    Returns:
        Plotly Figure object
    """
    # Author: RSK World (https://rskworld.in | help@rskworld.in | +91 93305 39277)
    
    num_timeframes = len(data_dict)
    fig = make_subplots(
        rows=num_timeframes, cols=1,
        shared_xaxes=True,
        vertical_spacing=0.05,
        subplot_titles=list(data_dict.keys())
    )
    
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728']
    
    for i, (timeframe, data) in enumerate(data_dict.items()):
        fig.add_trace(
            go.Candlestick(
                x=data.index,
                open=data['Open'],
                high=data['High'],
                low=data['Low'],
                close=data['Close'],
                name=timeframe,
                increasing_line_color='#26a69a',
                decreasing_line_color='#ef5350'
            ),
            row=i+1, col=1
        )
    
    fig.update_layout(
        title=f'{ticker} Multi-Timeframe Analysis - RSK World',
        template='plotly_dark',
        height=300 * num_timeframes,
        showlegend=False
    )
    
    fig.update_xaxes(rangeslider_visible=False)
    
    return fig

