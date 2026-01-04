"""
Performance Metrics Component
Displays key performance indicators and metrics cards.
"""

import plotly.graph_objects as go
import plotly.express as px


def create_kpi_cards(data_loader, year):
    """
    Create KPI metrics for display.
    
    Args:
        data_loader: DataLoader instance
        year (int): Year to display
        
    Returns:
        dict: Dictionary containing KPI values
    """
    stats = data_loader.get_summary_statistics(year)
    
    # Calculate growth if previous year data exists
    try:
        prev_stats = data_loader.get_summary_statistics(year - 1)
        sales_growth = ((stats['total_sales'] - prev_stats['total_sales']) / prev_stats['total_sales']) * 100
        profit_growth = ((stats['total_profit'] - prev_stats['total_profit']) / prev_stats['total_profit']) * 100
        orders_growth = ((stats['total_orders'] - prev_stats['total_orders']) / prev_stats['total_orders']) * 100
    except:
        sales_growth = 0
        profit_growth = 0
        orders_growth = 0
    
    kpis = {
        'total_sales': {
            'value': stats['total_sales'],
            'growth': sales_growth,
            'label': 'Total Sales'
        },
        'total_profit': {
            'value': stats['total_profit'],
            'growth': profit_growth,
            'label': 'Total Profit'
        },
        'total_orders': {
            'value': stats['total_orders'],
            'growth': orders_growth,
            'label': 'Total Orders'
        },
        'avg_order_value': {
            'value': stats['avg_order_value'],
            'growth': 0,
            'label': 'Avg Order Value'
        }
    }
    
    return kpis


def create_gauge_chart(value, max_value, title):
    """
    Create a gauge chart for a metric.
    
    Args:
        value (float): Current value
        max_value (float): Maximum value for the gauge
        title (str): Chart title
        
    Returns:
        plotly.graph_objects.Figure: Gauge chart figure
    """
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=value,
        title={'text': title},
        delta={'reference': max_value * 0.8},
        gauge={
            'axis': {'range': [None, max_value]},
            'bar': {'color': "#3b82f6"},
            'steps': [
                {'range': [0, max_value * 0.5], 'color': "#fee2e2"},
                {'range': [max_value * 0.5, max_value * 0.8], 'color': "#fef3c7"},
                {'range': [max_value * 0.8, max_value], 'color': "#d1fae5"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': max_value * 0.9
            }
        }
    ))
    
    fig.update_layout(
        height=300,
        margin=dict(l=20, r=20, t=50, b=20)
    )
    
    return fig


def create_profit_margin_chart(data_loader, year):
    """
    Create a chart showing profit margins by category.
    
    Args:
        data_loader: DataLoader instance
        year (int): Year to display
        
    Returns:
        plotly.graph_objects.Figure: Chart figure
    """
    category_data = data_loader.get_data_by_category(year)
    category_data['Profit_Margin'] = (category_data['Total_Profit'] / category_data['Total_Sales']) * 100
    category_data = category_data.sort_values('Profit_Margin', ascending=False)
    
    fig = go.Figure(go.Bar(
        x=category_data['Category'],
        y=category_data['Profit_Margin'],
        marker=dict(
            color=category_data['Profit_Margin'],
            colorscale='RdYlGn',
            showscale=True,
            colorbar=dict(title="Margin %")
        ),
        text=category_data['Profit_Margin'].apply(lambda x: f'{x:.1f}%'),
        textposition='outside',
        hovertemplate='<b>%{x}</b><br>Profit Margin: %{y:.2f}%<extra></extra>'
    ))
    
    fig.update_layout(
        title=f'Profit Margin by Category - {year}',
        xaxis_title='Category',
        yaxis_title='Profit Margin (%)',
        height=400,
        template='plotly_white',
        showlegend=False
    )
    
    return fig


def create_top_products_chart(data_loader, year, top_n=10):
    """
    Create a chart showing top products by sales.
    
    Args:
        data_loader: DataLoader instance
        year (int): Year to display
        top_n (int): Number of top products to show
        
    Returns:
        plotly.graph_objects.Figure: Chart figure
    """
    df = data_loader.load_year_data(year)
    
    product_data = df.groupby('Product').agg({
        'Sales': 'sum',
        'Quantity': 'sum'
    }).reset_index()
    
    product_data = product_data.sort_values('Sales', ascending=False).head(top_n)
    product_data = product_data.sort_values('Sales', ascending=True)
    
    fig = go.Figure(go.Bar(
        x=product_data['Sales'],
        y=product_data['Product'],
        orientation='h',
        marker=dict(color='#8b5cf6'),
        text=product_data['Sales'].apply(lambda x: f'${x/1000:.1f}K'),
        textposition='outside',
        hovertemplate='<b>%{y}</b><br>Sales: $%{x:,.2f}<br>Quantity: ' + 
                      product_data['Quantity'].astype(str) + '<extra></extra>'
    ))
    
    fig.update_layout(
        title=f'Top {top_n} Products by Sales - {year}',
        xaxis_title='Sales ($)',
        yaxis_title='Product',
        height=450,
        template='plotly_white',
        showlegend=False
    )
    
    return fig
