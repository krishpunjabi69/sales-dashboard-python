# Sales Analytics Dashboard

A comprehensive sales analytics dashboard built with Python, featuring interactive visualizations and data analysis for sales data from 2022-2024.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.29.0-red.svg)
![Plotly](https://img.shields.io/badge/Plotly-5.18.0-purple.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## Project Overview

This project implements a production-ready sales analytics dashboard using Python and modern data visualization libraries. It follows atomic design principles with modular, reusable components for different chart types and analyses.

### Key Features

- **Interactive Visualizations**: Multiple chart types including bar charts, pie charts, line graphs, heatmaps, and sunburst diagrams
- **Comprehensive Analytics**: Sales overview, category analysis, regional performance, and KPI tracking
- **Multi-Year Comparison**: Compare sales performance across 2022, 2023, and 2024
- **Modern UI**: Clean, responsive interface built with Streamlit
- **Modular Architecture**: Atomic design principle with reusable components
- **Mock Data Generation**: Kaggle-style sales data generator included

## Project Architecture

The project follows atomic design principles with a modular component structure:

```
sales-dashboard-python/
├── components/              # Reusable chart components (Atoms)
│   ├── __init__.py
│   ├── sales_overview.py   # Sales and profit overview charts
│   ├── category_analysis.py # Category-based analysis charts
│   ├── regional_analysis.py # Regional performance charts
│   └── performance_metrics.py # KPI and metric components
├── data/                    # Generated sales data (CSV files)
│   ├── sales_2022.csv
│   ├── sales_2023.csv
│   └── sales_2024.csv
├── data_generator.py        # Mock data generation utility
├── data_loader.py          # Data loading and processing utility
├── dashboard.py            # Main dashboard application
├── requirements.txt        # Python dependencies
├── .gitignore             # Git ignore file
└── README.md              # Project documentation
```

## Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/sales-dashboard-python.git
   cd sales-dashboard-python
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Generate mock sales data**
   ```bash
   python data_generator.py
   ```
   This will create three CSV files in the `data/` directory with sales data for 2022, 2023, and 2024.

5. **Run the dashboard**
   ```bash
   streamlit run dashboard.py
   ```

6. **Open your browser**
   The dashboard will automatically open at `http://localhost:8501`

## Components Overview

### 1. Sales Overview Component (`sales_overview.py`)
- **Sales & Profit Overview Chart**: Bar chart comparing total sales and profit across years
- **Monthly Trend Chart**: Line chart showing sales and profit trends by month

### 2. Category Analysis Component (`category_analysis.py`)
- **Category Pie Chart**: Distribution of sales by product category
- **Profit by Category Bar Chart**: Horizontal bar chart showing profit per category
- **Category Comparison Chart**: Multi-year category comparison

### 3. Regional Analysis Component (`regional_analysis.py`)
- **Regional Bar Chart**: Sales performance by geographic region
- **Regional Sunburst Chart**: Hierarchical view of regions and categories
- **Regional Heatmap**: Performance heatmap across years and regions

### 4. Performance Metrics Component (`performance_metrics.py`)
- **KPI Cards**: Key performance indicators with growth metrics
- **Profit Margin Chart**: Profit margins by category
- **Top Products Chart**: Best-selling products ranking

## Python Functions & Utilities

### Data Generator (`data_generator.py`)

**Core Functions:**
- `generate_sales_data(year, num_records)`: Generates realistic mock sales data
- `save_data_to_csv(df, year, output_dir)`: Saves data to CSV files
- `generate_all_years_data()`: Generates data for all three years

**Data Fields Generated:**
- Order ID, Date, Ship Date
- Category, Product
- Region, City
- Customer Segment
- Quantity, Unit Price
- Sales, Discount, Profit

### Data Loader (`data_loader.py`)

**Core Functions:**
- `load_year_data(year)`: Load data for specific year
- `load_all_years()`: Load all available years
- `get_combined_data()`: Combine data from all years
- `get_summary_statistics(year)`: Calculate summary statistics
- `get_data_by_category(year)`: Aggregate data by category
- `get_data_by_region(year)`: Aggregate data by region
- `get_monthly_trends(year)`: Calculate monthly trends

### Chart Components (`components/`)

Each component module exports functions that return Plotly figure objects:
- All functions accept `data_loader` and optional `year` parameters
- Returns: `plotly.graph_objects.Figure` objects
- Configurable with hover templates and styling

## Data Schema

The generated sales data follows this schema:

| Column | Type | Description |
|--------|------|-------------|
| Order_ID | String | Unique order identifier |
| Order_Date | Date | Date when order was placed |
| Ship_Date | Date | Date when order was shipped |
| Category | String | Product category (Electronics, Clothing, etc.) |
| Product | String | Specific product name |
| Region | String | Geographic region (North America, Europe, Asia, etc.) |
| City | String | City where order was placed |
| Customer_Segment | String | Customer type (Consumer, Corporate, Home Office) |
| Quantity | Integer | Number of items ordered |
| Unit_Price | Float | Price per unit |
| Sales | Float | Total sales amount |
| Discount | Float | Discount percentage applied |
| Profit | Float | Profit amount |

## Dashboard Features

### Key Performance Indicators (KPIs)
- **Total Sales**: Cumulative sales with year-over-year growth
- **Total Profit**: Cumulative profit with growth percentage
- **Total Orders**: Number of orders processed
- **Average Order Value**: Mean sales per order

### Interactive Features
- **Year Selector**: Toggle between 2022, 2023, and 2024 data
- **Responsive Charts**: All charts are interactive with hover information
- **Data Table**: Raw data preview with first 100 records
- **Expandable Sections**: Collapsible data views for better organization

## Customization

### Adding New Chart Components

1. Create a new file in `components/` directory
2. Define chart functions that accept `data_loader` and return Plotly figures
3. Import and use in `dashboard.py`

Example:
```python
# components/custom_chart.py
import plotly.graph_objects as go

def create_custom_chart(data_loader, year):
    data = data_loader.load_year_data(year)
    # Process data and create chart
    fig = go.Figure(...)
    return fig
```

### Modifying Data Generation

Edit `data_generator.py` to customize:
- Product categories and products
- Geographic regions and cities
- Price ranges
- Profit margins
- Date ranges

## Performance Considerations

- **Data Caching**: Data loader implements caching for loaded datasets
- **Lazy Loading**: Charts are generated only when displayed
- **Optimized Aggregations**: Pre-aggregated data for better performance
- **Responsive Design**: Charts adapt to container width

## Troubleshooting

### Common Issues

**Issue**: `FileNotFoundError: Data file not found`
- **Solution**: Run `python data_generator.py` to generate data files

**Issue**: Module import errors
- **Solution**: Ensure all dependencies are installed with `pip install -r requirements.txt`

**Issue**: Port already in use
- **Solution**: Specify a different port: `streamlit run dashboard.py --server.port 8502`

**Issue**: Charts not displaying
- **Solution**: Clear Streamlit cache: `streamlit cache clear`

## Development

### Running Tests
```bash
# Run data generation test
python data_generator.py

# Test data loading
python -c "from data_loader import DataLoader; dl = DataLoader(); print(dl.get_summary_statistics(2024))"
```

### Code Style
- Follow PEP 8 guidelines
- Use type hints where applicable
- Document functions with docstrings

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Data structure inspired by Kaggle sales datasets
- Built with [Streamlit](https://streamlit.io/)
- Charts powered by [Plotly](https://plotly.com/python/)
- Data manipulation with [Pandas](https://pandas.pydata.org/)

## Contact

For questions or feedback, please open an issue on GitHub.

---
