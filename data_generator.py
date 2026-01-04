"""
Data Generator Utility
This module generates mock sales data for years 2022, 2023, and 2024.
Inspired by typical Kaggle sales datasets with realistic patterns.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random


def generate_sales_data(year, num_records=1000):
    """
    Generate mock sales data for a given year.
    
    Args:
        year (int): Year for which to generate data
        num_records (int): Number of sales records to generate
        
    Returns:
        pd.DataFrame: Generated sales data
    """
    np.random.seed(year)  # For reproducibility
    random.seed(year)
    
    # Product categories and products
    categories = ['Electronics', 'Clothing', 'Home & Garden', 'Sports', 'Books', 'Food & Beverages']
    products = {
        'Electronics': ['Laptop', 'Smartphone', 'Tablet', 'Headphones', 'Camera'],
        'Clothing': ['T-Shirt', 'Jeans', 'Jacket', 'Sneakers', 'Dress'],
        'Home & Garden': ['Furniture', 'Lamp', 'Kitchen Set', 'Plant', 'Rug'],
        'Sports': ['Tennis Racket', 'Football', 'Yoga Mat', 'Dumbbells', 'Bicycle'],
        'Books': ['Fiction Novel', 'Cookbook', 'Biography', 'Textbook', 'Magazine'],
        'Food & Beverages': ['Coffee', 'Tea', 'Snacks', 'Juice', 'Chocolate']
    }
    
    # Regions and cities
    regions = ['North America', 'Europe', 'Asia', 'South America', 'Africa', 'Oceania']
    cities = {
        'North America': ['New York', 'Los Angeles', 'Chicago', 'Toronto', 'Mexico City'],
        'Europe': ['London', 'Paris', 'Berlin', 'Madrid', 'Rome'],
        'Asia': ['Tokyo', 'Mumbai', 'Shanghai', 'Dubai', 'Singapore'],
        'South America': ['São Paulo', 'Buenos Aires', 'Lima', 'Bogotá', 'Santiago'],
        'Africa': ['Cairo', 'Lagos', 'Nairobi', 'Johannesburg', 'Casablanca'],
        'Oceania': ['Sydney', 'Melbourne', 'Auckland', 'Brisbane', 'Perth']
    }
    
    # Customer segments
    segments = ['Consumer', 'Corporate', 'Home Office']
    
    # Generate data
    data = []
    start_date = datetime(year, 1, 1)
    end_date = datetime(year, 12, 31)
    
    for _ in range(num_records):
        # Random date
        days_diff = (end_date - start_date).days
        random_days = random.randint(0, days_diff)
        order_date = start_date + timedelta(days=random_days)
        
        # Random category and product
        category = random.choice(categories)
        product = random.choice(products[category])
        
        # Random region and city
        region = random.choice(regions)
        city = random.choice(cities[region])
        
        # Random segment
        segment = random.choice(segments)
        
        # Random quantity (1-10)
        quantity = random.randint(1, 10)
        
        # Price based on category (with some randomness)
        base_prices = {
            'Electronics': random.uniform(200, 1500),
            'Clothing': random.uniform(20, 150),
            'Home & Garden': random.uniform(50, 500),
            'Sports': random.uniform(30, 300),
            'Books': random.uniform(10, 50),
            'Food & Beverages': random.uniform(5, 30)
        }
        unit_price = base_prices[category]
        
        # Calculate sales
        sales = quantity * unit_price
        
        # Profit margin (15-35% depending on category)
        profit_margins = {
            'Electronics': random.uniform(0.10, 0.20),
            'Clothing': random.uniform(0.25, 0.40),
            'Home & Garden': random.uniform(0.20, 0.35),
            'Sports': random.uniform(0.20, 0.30),
            'Books': random.uniform(0.15, 0.25),
            'Food & Beverages': random.uniform(0.10, 0.20)
        }
        profit = sales * profit_margins[category]
        
        # Discount (0-20%)
        discount = random.uniform(0, 0.20)
        discount_amount = sales * discount
        
        # Final values
        final_sales = sales - discount_amount
        final_profit = profit - discount_amount
        
        data.append({
            'Order_ID': f'ORD-{year}-{_+1:05d}',
            'Order_Date': order_date.strftime('%Y-%m-%d'),
            'Ship_Date': (order_date + timedelta(days=random.randint(1, 7))).strftime('%Y-%m-%d'),
            'Category': category,
            'Product': product,
            'Region': region,
            'City': city,
            'Customer_Segment': segment,
            'Quantity': quantity,
            'Unit_Price': round(unit_price, 2),
            'Sales': round(final_sales, 2),
            'Discount': round(discount * 100, 2),
            'Profit': round(final_profit, 2)
        })
    
    return pd.DataFrame(data)


def save_data_to_csv(df, year, output_dir='data'):
    """
    Save dataframe to CSV file.
    
    Args:
        df (pd.DataFrame): Data to save
        year (int): Year of the data
        output_dir (str): Output directory
    """
    import os
    os.makedirs(output_dir, exist_ok=True)
    
    filename = f'{output_dir}/sales_{year}.csv'
    df.to_csv(filename, index=False)
    print(f'Data saved to {filename}')
    return filename


def generate_all_years_data():
    """
    Generate sales data for all years (2022, 2023, 2024).
    """
    years = [2022, 2023, 2024]
    all_data = {}
    
    for year in years:
        print(f'Generating data for {year}...')
        df = generate_sales_data(year, num_records=1000)
        save_data_to_csv(df, year)
        all_data[year] = df
        print(f'Generated {len(df)} records for {year}')
    
    return all_data


if __name__ == '__main__':
    generate_all_years_data()
