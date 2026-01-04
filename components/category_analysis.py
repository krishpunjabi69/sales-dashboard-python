"""
Category Analysis Chart Component
Displays sales distribution by product category.
"""

import plotly.graph_objects as go
import plotly.express as px


def create_category_pie_chart(data_loader, year):
    """
    Create a pie chart showing sales by category.
    
    Args:
        data_loader: DataLoader instance
        year (int): Year to display
        
    Returns:
        plotly.graph_objects.Figure: Chart figure
    """
    category_data = data_loader.get_data_by_category(year)
    
    fig = px.pie(
        category_data,
        values='Total_Sales',
        names='Category',
        title=f'Sales Distribution by Category - {year}',
        hole=0.4,
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    
    fig.update_traces(
        textposition='inside',
        textinfo='percent+label',
        hovertemplate='<b>%{label}</b><br>Sales: $%{value:,.2f}<br>Percentage: %{percent}<extra></extra>'
    )
    
    fig.update_layout(
        height=450,
        showlegend=True,
        legend=dict(
            orientation="v",
            yanchor="middle",
            y=0.5,
            xanchor="left",
            x=1.02
        )
    )
    
    return fig


def create_category_bar_chart(data_loader, year):
    """
    Create a horizontal bar chart showing profit by category.
    
    Args:
        data_loader: DataLoader instance
        year (int): Year to display
        
    Returns:
        plotly.graph_objects.Figure: Chart figure
    """
    category_data = data_loader.get_data_by_category(year)
    category_data = category_data.sort_values('Total_Profit', ascending=True)
    
    fig = go.Figure(go.Bar(
        x=category_data['Total_Profit'],
        y=category_data['Category'],
        orientation='h',
        marker=dict(
            color=category_data['Total_Profit'],
            colorscale='Viridis',
            showscale=True
        ),
        text=category_data['Total_Profit'].apply(lambda x: f'${x:,.0f}'),
        textposition='outside',
        hovertemplate='<b>%{y}</b><br>Profit: $%{x:,.2f}<extra></extra>'
    ))
    
    fig.update_layout(
        title=f'Profit by Category - {year}',
        xaxis_title='Profit ($)',
        yaxis_title='Category',
        height=400,
        template='plotly_white',
        showlegend=False
    )
    
    return fig


def create_category_comparison_chart(data_loader):
    """
    Create a grouped bar chart comparing categories across years.
    
    Args:
        data_loader: DataLoader instance
        
    Returns:
        plotly.graph_objects.Figure: Chart figure
    """
    years = [2022, 2023, 2024]
    fig = go.Figure()
    
    for year in years:
        category_data = data_loader.get_data_by_category(year)
        
        fig.add_trace(go.Bar(
            name=str(year),
            x=category_data['Category'],
            y=category_data['Total_Sales'],
            hovertemplate=f'<b>%{{x}}</b><br>Year: {year}<br>Sales: $%{{y:,.2f}}<extra></extra>'
        ))
    
    fig.update_layout(
        title='Category Sales Comparison (2022-2024)',
        xaxis_title='Category',
        yaxis_title='Sales ($)',
        barmode='group',
        height=450,
        template='plotly_white',
        hovermode='x unified'
    )
    
    return fig
