#!/usr/bin/env python3
"""
Setup Script for Sales Dashboard
Automates the setup process for the sales dashboard application.
"""

import os
import sys
import subprocess


def print_header(text):
    """Print a formatted header."""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60 + "\n")


def check_python_version():
    """Check if Python version meets requirements."""
    print_header("Checking Python Version")
    
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Error: Python 3.8 or higher is required")
        print(f"   Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    
    print(f"✅ Python version: {version.major}.{version.minor}.{version.micro}")
    return True


def install_dependencies():
    """Install required Python packages."""
    print_header("Installing Dependencies")
    
    try:
        print("📦 Installing packages from requirements.txt...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing dependencies: {e}")
        return False


def generate_data():
    """Generate mock sales data."""
    print_header("Generating Sales Data")
    
    try:
        print("📊 Generating mock sales data for 2022, 2023, and 2024...")
        subprocess.check_call([sys.executable, "data_generator.py"])
        print("✅ Data generated successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error generating data: {e}")
        return False


def verify_setup():
    """Verify that all files are in place."""
    print_header("Verifying Setup")
    
    required_files = [
        "dashboard.py",
        "data_loader.py",
        "data_generator.py",
        "requirements.txt",
        "README.md"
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


def print_next_steps():
    """Print instructions for running the dashboard."""
    print_header("Setup Complete!")
    
    print("🎉 Your sales dashboard is ready to use!\n")
    print("To start the dashboard, run:")
    print("  streamlit run dashboard.py\n")
    print("The dashboard will open in your default web browser at:")
    print("  http://localhost:8501\n")
    print("📚 For more information, see README.md")
    print()


def main():
    """Main setup function."""
    print("\n" + "🚀" * 30)
    print("  SALES DASHBOARD SETUP")
    print("🚀" * 30)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("\n⚠️  Warning: Some dependencies may not have installed correctly")
        response = input("Continue anyway? (y/n): ")
        if response.lower() != 'y':
            sys.exit(1)
    
    # Generate data
    if not generate_data():
        print("\n⚠️  Warning: Data generation failed")
        response = input("Continue anyway? (y/n): ")
        if response.lower() != 'y':
            sys.exit(1)
    
    # Verify setup
    if not verify_setup():
        print("\n⚠️  Warning: Some files are missing")
    
    # Print next steps
    print_next_steps()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Setup cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Setup failed with error: {e}")
        sys.exit(1)
