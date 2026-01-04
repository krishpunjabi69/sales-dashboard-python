"""
Sales Dashboard Application
Main application file for the sales analytics dashboard.
"""

import streamlit as st
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from data_loader import DataLoader
from components import (
    create_sales_overview_chart,
    create_monthly_trend_chart,
    create_category_pie_chart,
    create_category_bar_chart,
    create_category_comparison_chart,
    create_region_bar_chart,
    create_region_sunburst_chart,
    create_region_heatmap,
    create_kpi_cards,
    create_profit_margin_chart,
    create_top_products_chart
)


# Page configuration
st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        padding: 0rem 1rem;
    }
    .stMetric {
        background-color: #f0f2f6;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    h1 {
        color: #1f2937;
        font-weight: 700;
    }
    h2 {
        color: #374151;
        font-weight: 600;
        margin-top: 2rem;
    }
    h3 {
        color: #4b5563;
        font-weight: 600;
    }
    .css-1d391kg {
        padding-top: 3rem;
    }
    </style>
""", unsafe_allow_html=True)


def load_data():
    """Initialize and cache data loader."""
    return DataLoader()


def display_kpi_cards(kpis):
    """Display KPI metrics in cards."""
    cols = st.columns(4)
    
    metrics = [
        ('total_sales', '💰', 'currency'),
        ('total_profit', '📈', 'currency'),
        ('total_orders', '🛒', 'number'),
        ('avg_order_value', '💵', 'currency')
    ]
    
    for idx, (key, icon, format_type) in enumerate(metrics):
        with cols[idx]:
            kpi = kpis[key]
            if format_type == 'currency':
                value_str = f"${kpi['value']:,.0f}"
            else:
                value_str = f"{kpi['value']:,.0f}"
            
            delta = f"{kpi['growth']:+.1f}%" if kpi['growth'] != 0 else None
            st.metric(
                label=f"{icon} {kpi['label']}",
                value=value_str,
                delta=delta
            )


def main():
    """Main application function."""
    
    # Title and description
    st.title("📊 Sales Analytics Dashboard")
    st.markdown("### Comprehensive sales analysis for 2022, 2023, and 2024")
    st.markdown("---")
    
    # Initialize data loader
    try:
        data_loader = load_data()
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        st.info("Please make sure to run `python data_generator.py` first to generate the data files.")
        return
    
    # Sidebar
    st.sidebar.title("⚙️ Dashboard Controls")
    st.sidebar.markdown("---")
    
    # Year selector
    selected_year = st.sidebar.selectbox(
        "Select Year",
        options=[2022, 2023, 2024],
        index=2
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📋 Quick Stats")
    try:
        stats = data_loader.get_summary_statistics(selected_year)
        st.sidebar.metric("Total Records", f"{stats['total_orders']:,}")
        st.sidebar.metric("Avg Discount", f"{stats['avg_discount']:.1f}%")
        st.sidebar.metric("Total Quantity", f"{stats['total_quantity']:,}")
    except Exception as e:
        st.sidebar.error("Unable to load stats")
    
    st.sidebar.markdown("---")
    st.sidebar.info("💡 **Tip**: Use the year selector to compare different periods.")
    
    # Main content area
    try:
        # KPI Cards
        st.markdown("## 📈 Key Performance Indicators")
        kpis = create_kpi_cards(data_loader, selected_year)
        display_kpi_cards(kpis)
        
        st.markdown("---")
        
        # Sales Overview Section
        st.markdown("## 💹 Sales Overview")
        col1, col2 = st.columns(2)
        
        with col1:
            fig = create_sales_overview_chart(data_loader)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = create_monthly_trend_chart(data_loader, selected_year)
            st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("---")
        
        # Category Analysis Section
        st.markdown("## 📦 Category Analysis")
        col1, col2 = st.columns(2)
        
        with col1:
            fig = create_category_pie_chart(data_loader, selected_year)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = create_category_bar_chart(data_loader, selected_year)
            st.plotly_chart(fig, use_container_width=True)
        
        # Category comparison across years
        st.markdown("### 📊 Multi-Year Category Comparison")
        fig = create_category_comparison_chart(data_loader)
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("---")
        
        # Regional Analysis Section
        st.markdown("## 🌍 Regional Analysis")
        col1, col2 = st.columns(2)
        
        with col1:
            fig = create_region_bar_chart(data_loader, selected_year)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = create_region_sunburst_chart(data_loader, selected_year)
            st.plotly_chart(fig, use_container_width=True)
        
        # Regional heatmap
        st.markdown("### 🔥 Regional Performance Heatmap")
        fig = create_region_heatmap(data_loader)
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("---")
        
        # Performance Metrics Section
        st.markdown("## 📊 Performance Metrics")
        col1, col2 = st.columns(2)
        
        with col1:
            fig = create_profit_margin_chart(data_loader, selected_year)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = create_top_products_chart(data_loader, selected_year, top_n=10)
            st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("---")
        
        # Data Table Section
        st.markdown("## 📋 Raw Data Preview")
        with st.expander("Click to view raw data"):
            df = data_loader.load_year_data(selected_year)
            st.dataframe(df.head(100), use_container_width=True)
            st.info(f"Showing first 100 rows of {len(df)} total records for {selected_year}")
        
        # Footer
        st.markdown("---")
        st.markdown("""
        <div style='text-align: center; color: #6b7280; padding: 2rem 0;'>
            <p><strong>Sales Analytics Dashboard</strong> | Built with Python & Streamlit</p>
            <p>Data generated from mock Kaggle-style datasets</p>
        </div>
        """, unsafe_allow_html=True)
        
    except Exception as e:
        st.error(f"Error displaying dashboard: {str(e)}")
        st.exception(e)


if __name__ == "__main__":
    main()
