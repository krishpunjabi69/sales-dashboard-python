"""
Data Loader Utility
This module handles loading and preprocessing of sales data.
"""

import pandas as pd
import os


class DataLoader:
    """
    Class to handle loading and processing of sales data.
    """
    
    def __init__(self, data_dir='data'):
        """
        Initialize DataLoader.
        
        Args:
            data_dir (str): Directory containing data files
        """
        self.data_dir = data_dir
        self.data_cache = {}
    
    def load_year_data(self, year):
        """
        Load sales data for a specific year.
        
        Args:
            year (int): Year to load data for
            
        Returns:
            pd.DataFrame: Sales data for the year
        """
        if year in self.data_cache:
            return self.data_cache[year]
        
        filename = f'{self.data_dir}/sales_{year}.csv'
        
        if not os.path.exists(filename):
            raise FileNotFoundError(f'Data file not found: {filename}')
        
        df = pd.read_csv(filename)
        df['Order_Date'] = pd.to_datetime(df['Order_Date'])
        df['Ship_Date'] = pd.to_datetime(df['Ship_Date'])
        
        self.data_cache[year] = df
        return df
    
    def load_all_years(self):
        """
        Load sales data for all available years.
        
        Returns:
            dict: Dictionary with year as key and dataframe as value
        """
        years = [2022, 2023, 2024]
        all_data = {}
        
        for year in years:
            try:
                all_data[year] = self.load_year_data(year)
            except FileNotFoundError:
                print(f'Warning: Data for {year} not found')
        
        return all_data
    
    def get_combined_data(self):
        """
        Get combined data from all years.
        
        Returns:
            pd.DataFrame: Combined data from all years
        """
        all_data = self.load_all_years()
        
        if not all_data:
            raise ValueError('No data available')
        
        combined = pd.concat(all_data.values(), ignore_index=True)
        return combined
    
    def get_summary_statistics(self, year=None):
        """
        Get summary statistics for the data.
        
        Args:
            year (int, optional): Year to get statistics for. If None, uses all years.
            
        Returns:
            dict: Summary statistics
        """
        if year:
            df = self.load_year_data(year)
        else:
            df = self.get_combined_data()
        
        stats = {
            'total_sales': df['Sales'].sum(),
            'total_profit': df['Profit'].sum(),
            'total_orders': len(df),
            'avg_order_value': df['Sales'].mean(),
            'total_quantity': df['Quantity'].sum(),
            'avg_discount': df['Discount'].mean()
        }
        
        return stats
    
    def get_data_by_category(self, year=None):
        """
        Get sales data grouped by category.
        
        Args:
            year (int, optional): Year to filter by
            
        Returns:
            pd.DataFrame: Data grouped by category
        """
        if year:
            df = self.load_year_data(year)
        else:
            df = self.get_combined_data()
        
        category_data = df.groupby('Category').agg({
            'Sales': 'sum',
            'Profit': 'sum',
            'Quantity': 'sum',
            'Order_ID': 'count'
        }).reset_index()
        
        category_data.columns = ['Category', 'Total_Sales', 'Total_Profit', 'Total_Quantity', 'Order_Count']
        return category_data
    
    def get_data_by_region(self, year=None):
        """
        Get sales data grouped by region.
        
        Args:
            year (int, optional): Year to filter by
            
        Returns:
            pd.DataFrame: Data grouped by region
        """
        if year:
            df = self.load_year_data(year)
        else:
            df = self.get_combined_data()
        
        region_data = df.groupby('Region').agg({
            'Sales': 'sum',
            'Profit': 'sum',
            'Quantity': 'sum',
            'Order_ID': 'count'
        }).reset_index()
        
        region_data.columns = ['Region', 'Total_Sales', 'Total_Profit', 'Total_Quantity', 'Order_Count']
        return region_data
    
    def get_monthly_trends(self, year=None):
        """
        Get monthly sales trends.
        
        Args:
            year (int, optional): Year to filter by
            
        Returns:
            pd.DataFrame: Monthly trend data
        """
        if year:
            df = self.load_year_data(year)
        else:
            df = self.get_combined_data()
        
        df['Month'] = df['Order_Date'].dt.to_period('M')
        
        monthly_data = df.groupby('Month').agg({
            'Sales': 'sum',
            'Profit': 'sum',
            'Order_ID': 'count'
        }).reset_index()
        
        monthly_data['Month'] = monthly_data['Month'].astype(str)
        monthly_data.columns = ['Month', 'Total_Sales', 'Total_Profit', 'Order_Count']
        
        return monthly_data
