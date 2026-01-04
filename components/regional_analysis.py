"""
Regional Analysis Chart Component
Displays sales distribution by geographic region.
"""

import plotly.graph_objects as go
import plotly.express as px


def create_region_bar_chart(data_loader, year):
    """
    Create a bar chart showing sales by region.
    
    Args:
        data_loader: DataLoader instance
        year (int): Year to display
        
    Returns:
        plotly.graph_objects.Figure: Chart figure
    """
    region_data = data_loader.get_data_by_region(year)
    region_data = region_data.sort_values('Total_Sales', ascending=False)
    
    fig = go.Figure(go.Bar(
        x=region_data['Region'],
        y=region_data['Total_Sales'],
        marker=dict(
            color=region_data['Total_Sales'],
            colorscale='Blues',
            showscale=False
        ),
        text=region_data['Total_Sales'].apply(lambda x: f'${x/1000:.1f}K'),
        textposition='outside',
        hovertemplate='<b>%{x}</b><br>Sales: $%{y:,.2f}<extra></extra>'
    ))
    
    fig.update_layout(
        title=f'Sales by Region - {year}',
        xaxis_title='Region',
        yaxis_title='Sales ($)',
        height=400,
        template='plotly_white',
        showlegend=False
    )
    
    return fig


def create_region_sunburst_chart(data_loader, year):
    """
    Create a sunburst chart showing region and category hierarchy.
    
    Args:
        data_loader: DataLoader instance
        year (int): Year to display
        
    Returns:
        plotly.graph_objects.Figure: Chart figure
    """
    df = data_loader.load_year_data(year)
    
    # Aggregate data by region and category
    region_category = df.groupby(['Region', 'Category']).agg({
        'Sales': 'sum'
    }).reset_index()
    
    # Create hierarchical data
    labels = ['Total']
    parents = ['']
    values = [region_category['Sales'].sum()]
    
    # Add regions
    for region in region_category['Region'].unique():
        labels.append(region)
        parents.append('Total')
        region_sales = region_category[region_category['Region'] == region]['Sales'].sum()
        values.append(region_sales)
    
    # Add categories within regions
    for _, row in region_category.iterrows():
        labels.append(f"{row['Category']}")
        parents.append(row['Region'])
        values.append(row['Sales'])
    
    fig = go.Figure(go.Sunburst(
        labels=labels,
        parents=parents,
        values=values,
        branchvalues="total",
        hovertemplate='<b>%{label}</b><br>Sales: $%{value:,.2f}<br>Percentage: %{percentParent}<extra></extra>',
        marker=dict(colorscale='RdYlGn')
    ))
    
    fig.update_layout(
        title=f'Regional & Category Distribution - {year}',
        height=500
    )
    
    return fig


def create_region_heatmap(data_loader):
    """
    Create a heatmap showing regional performance over years.
    
    Args:
        data_loader: DataLoader instance
        
    Returns:
        plotly.graph_objects.Figure: Chart figure
    """
    years = [2022, 2023, 2024]
    all_data = []
    
    for year in years:
        region_data = data_loader.get_data_by_region(year)
        region_data['Year'] = year
        all_data.append(region_data)
    
    combined = pd.concat(all_data)
    
    # Pivot for heatmap
    pivot_data = combined.pivot(index='Region', columns='Year', values='Total_Sales')
    
    fig = go.Figure(data=go.Heatmap(
        z=pivot_data.values,
        x=pivot_data.columns,
        y=pivot_data.index,
        colorscale='Blues',
        hovertemplate='Year: %{x}<br>Region: %{y}<br>Sales: $%{z:,.2f}<extra></extra>',
        text=pivot_data.values,
        texttemplate='$%{z:.0f}',
        textfont={"size": 10}
    ))
    
    fig.update_layout(
        title='Regional Sales Heatmap (2022-2024)',
        xaxis_title='Year',
        yaxis_title='Region',
        height=400,
        template='plotly_white'
    )
    
    return fig


import pandas as pd
