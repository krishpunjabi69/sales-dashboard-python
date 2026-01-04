"""
Sales Overview Chart Component
Displays total sales and profit comparison across years.
"""

import plotly.graph_objects as go
import plotly.express as px


def create_sales_overview_chart(data_loader):
    """
    Create a bar chart showing sales and profit by year.
    
    Args:
        data_loader: DataLoader instance
        
    Returns:
        plotly.graph_objects.Figure: Chart figure
    """
    years = [2022, 2023, 2024]
    sales_data = []
    profit_data = []
    
    for year in years:
        try:
            stats = data_loader.get_summary_statistics(year)
            sales_data.append(stats['total_sales'])
            profit_data.append(stats['total_profit'])
        except:
            sales_data.append(0)
            profit_data.append(0)
    
    fig = go.Figure(data=[
        go.Bar(name='Sales', x=years, y=sales_data, marker_color='#3b82f6'),
        go.Bar(name='Profit', x=years, y=profit_data, marker_color='#10b981')
    ])
    
    fig.update_layout(
        title='Sales & Profit Overview (2022-2024)',
        xaxis_title='Year',
        yaxis_title='Amount ($)',
        barmode='group',
        height=400,
        hovermode='x unified',
        template='plotly_white'
    )
    
    return fig


def create_monthly_trend_chart(data_loader, year):
    """
    Create a line chart showing monthly sales trends.
    
    Args:
        data_loader: DataLoader instance
        year (int): Year to display
        
    Returns:
        plotly.graph_objects.Figure: Chart figure
    """
    monthly_data = data_loader.get_monthly_trends(year)
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=monthly_data['Month'],
        y=monthly_data['Total_Sales'],
        name='Sales',
        mode='lines+markers',
        line=dict(color='#3b82f6', width=3),
        marker=dict(size=8)
    ))
    
    fig.add_trace(go.Scatter(
        x=monthly_data['Month'],
        y=monthly_data['Total_Profit'],
        name='Profit',
        mode='lines+markers',
        line=dict(color='#10b981', width=3),
        marker=dict(size=8)
    ))
    
    fig.update_layout(
        title=f'Monthly Sales & Profit Trend - {year}',
        xaxis_title='Month',
        yaxis_title='Amount ($)',
        height=400,
        hovermode='x unified',
        template='plotly_white'
    )
    
    return fig
