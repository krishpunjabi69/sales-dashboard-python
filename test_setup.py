#!/usr/bin/env python3
"""
Test Script for Sales Dashboard
Verifies that all components are working correctly.
"""

import sys
import os


def test_imports():
    """Test that all required modules can be imported."""
    print("Testing imports...")
    
    try:
        import pandas as pd
        print("✅ pandas")
    except ImportError as e:
        print(f"❌ pandas: {e}")
        return False
    
    try:
        import plotly.graph_objects as go
        print("✅ plotly")
    except ImportError as e:
        print(f"❌ plotly: {e}")
        return False
    
    try:
        import streamlit as st
        print("✅ streamlit")
    except ImportError as e:
        print(f"❌ streamlit: {e}")
        return False
    
    try:
        import numpy as np
        print("✅ numpy")
    except ImportError as e:
        print(f"❌ numpy: {e}")
        return False
    
    return True


def test_project_structure():
    """Test that all required files and directories exist."""
    print("\nTesting project structure...")
    
    required_files = [
        "dashboard.py",
        "data_loader.py",
        "data_generator.py",
        "requirements.txt",
        "README.md",
        "setup.py"
    ]
    
    required_dirs = [
        "components",
        "data"
    ]
    
    all_good = True
    
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - Missing!")
            all_good = False
    
    for directory in required_dirs:
        if os.path.exists(directory):
            print(f"✅ {directory}/")
        else:
            print(f"❌ {directory}/ - Missing!")
            all_good = False
    
    return all_good


def test_data_files():
    """Test that data files exist and are valid."""
    print("\nTesting data files...")
    
    years = [2022, 2023, 2024]
    all_good = True
    
    for year in years:
        filename = f"data/sales_{year}.csv"
        if os.path.exists(filename):
            file_size = os.path.getsize(filename)
            print(f"✅ {filename} ({file_size:,} bytes)")
        else:
            print(f"❌ {filename} - Missing!")
            all_good = False
    
    return all_good


def test_data_loader():
    """Test that the data loader works correctly."""
    print("\nTesting data loader...")
    
    try:
        from data_loader import DataLoader
        
        loader = DataLoader()
        print("✅ DataLoader initialized")
        
        # Test loading a year
        df = loader.load_year_data(2024)
        print(f"✅ Loaded 2024 data: {len(df)} records")
        
        # Test summary statistics
        stats = loader.get_summary_statistics(2024)
        print(f"✅ Summary statistics: ${stats['total_sales']:,.2f} in sales")
        
        # Test category data
        category_data = loader.get_data_by_category(2024)
        print(f"✅ Category data: {len(category_data)} categories")
        
        return True
        
    except Exception as e:
        print(f"❌ Data loader error: {e}")
        return False


def test_components():
    """Test that chart components can be imported."""
    print("\nTesting components...")
    
    try:
        from components import (
            create_sales_overview_chart,
            create_monthly_trend_chart,
            create_category_pie_chart,
            create_category_bar_chart,
            create_region_bar_chart,
            create_kpi_cards
        )
        print("✅ All chart components imported successfully")
        return True
        
    except Exception as e:
        print(f"❌ Component import error: {e}")
        return False


def test_chart_generation():
    """Test that charts can be generated."""
    print("\nTesting chart generation...")
    
    try:
        from data_loader import DataLoader
        from components import create_sales_overview_chart, create_kpi_cards
        
        loader = DataLoader()
        
        # Test sales overview chart
        fig = create_sales_overview_chart(loader)
        print("✅ Sales overview chart generated")
        
        # Test KPI cards
        kpis = create_kpi_cards(loader, 2024)
        print("✅ KPI cards generated")
        
        return True
        
    except Exception as e:
        print(f"❌ Chart generation error: {e}")
        return False


def main():
    """Run all tests."""
    print("\n" + "=" * 60)
    print("  SALES DASHBOARD TEST SUITE")
    print("=" * 60 + "\n")
    
    tests = [
        ("Imports", test_imports),
        ("Project Structure", test_project_structure),
        ("Data Files", test_data_files),
        ("Data Loader", test_data_loader),
        ("Components", test_components),
        ("Chart Generation", test_chart_generation)
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"\n❌ Test '{test_name}' failed with exception: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 60)
    print("  TEST SUMMARY")
    print("=" * 60 + "\n")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{status}: {test_name}")
    
    print(f"\n{'=' * 60}")
    print(f"  {passed}/{total} tests passed")
    print(f"{'=' * 60}\n")
    
    if passed == total:
        print("🎉 All tests passed! Your dashboard is ready to use.")
        print("\nTo start the dashboard, run:")
        print("  streamlit run dashboard.py\n")
        return 0
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
