# Contributing to Sales Analytics Dashboard

Thank you for considering contributing to the Sales Analytics Dashboard! This document provides guidelines for contributing to the project.

## 🌟 How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues. When creating a bug report, include:

- **Clear title and description**
- **Steps to reproduce** the issue
- **Expected behavior** vs actual behavior
- **Screenshots** if applicable
- **Environment details** (OS, Python version, etc.)

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion:

- **Use a clear title** describing the enhancement
- **Provide detailed description** of the suggested enhancement
- **Explain why** this enhancement would be useful
- **List examples** of how it would be used

### Pull Requests

1. **Fork the repository** and create your branch from `main`
2. **Follow the code style** guidelines below
3. **Add tests** if applicable
4. **Update documentation** if needed
5. **Ensure tests pass** before submitting
6. **Write a clear commit message**

## 🔧 Development Setup

1. Clone your fork:
   ```bash
   git clone https://github.com/YOUR_USERNAME/sales-dashboard-python.git
   cd sales-dashboard-python
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Generate test data:
   ```bash
   python data_generator.py
   ```

5. Run the dashboard:
   ```bash
   streamlit run dashboard.py
   ```

## 📝 Code Style Guidelines

### Python Style

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) style guide
- Use 4 spaces for indentation (no tabs)
- Maximum line length: 100 characters
- Use meaningful variable and function names
- Add docstrings to all functions and classes

Example:
```python
def calculate_profit_margin(sales, profit):
    """
    Calculate profit margin percentage.
    
    Args:
        sales (float): Total sales amount
        profit (float): Total profit amount
        
    Returns:
        float: Profit margin as a percentage
    """
    if sales == 0:
        return 0
    return (profit / sales) * 100
```

### Component Structure

When creating new chart components:

```python
"""
Component Name
Brief description of what this component does.
"""

import plotly.graph_objects as go


def create_my_chart(data_loader, year):
    """
    Create a specific type of chart.
    
    Args:
        data_loader: DataLoader instance
        year (int): Year to display
        
    Returns:
        plotly.graph_objects.Figure: Chart figure
    """
    # Load data
    data = data_loader.load_year_data(year)
    
    # Process data
    processed = process_data(data)
    
    # Create figure
    fig = go.Figure(...)
    
    # Configure layout
    fig.update_layout(...)
    
    return fig
```

### Documentation

- Add comments for complex logic
- Update README.md if adding new features
- Include examples in docstrings
- Keep documentation up-to-date

## 🧪 Testing

### Manual Testing

1. Generate fresh data:
   ```bash
   python data_generator.py
   ```

2. Test the dashboard:
   ```bash
   streamlit run dashboard.py
   ```

3. Verify all features:
   - Switch between years
   - Check all chart components
   - Verify KPI calculations
   - Test data table display

### Code Quality

Run these checks before submitting:

```bash
# Check Python syntax
python -m py_compile dashboard.py

# Check imports
python -c "from data_loader import DataLoader; from components import *"
```

## 🌲 Git Workflow

### Branch Naming

- `feature/description` - New features
- `fix/description` - Bug fixes
- `docs/description` - Documentation updates
- `refactor/description` - Code refactoring

### Commit Messages

Use clear, descriptive commit messages:

```
Add category comparison chart component

- Implement multi-year category comparison
- Add interactive hover information
- Update dashboard to include new chart
```

### Pull Request Process

1. Update your fork with the latest main branch
2. Create a new branch for your feature
3. Make your changes
4. Test thoroughly
5. Push to your fork
6. Create a pull request with:
   - Clear title and description
   - Screenshots if UI changes
   - List of changes made
   - Reference to related issues

## 📊 Adding New Chart Components

To add a new chart component:

1. **Create the component file** in `components/` directory
2. **Implement the chart function** following the structure above
3. **Add to `__init__.py`** in components directory
4. **Import in dashboard.py** and add to the UI
5. **Update README.md** with component description
6. **Test thoroughly** with different data

Example structure:
```python
# components/my_new_chart.py
import plotly.graph_objects as go

def create_my_new_chart(data_loader, year):
    """Create my new chart."""
    # Implementation
    return fig
```

```python
# components/__init__.py
from .my_new_chart import create_my_new_chart

__all__ = [
    # ... existing exports
    'create_my_new_chart'
]
```

```python
# dashboard.py
from components import create_my_new_chart

# In main():
fig = create_my_new_chart(data_loader, selected_year)
st.plotly_chart(fig, use_container_width=True)
```

## 🐛 Debugging Tips

- Use `st.write()` for debugging in Streamlit
- Check browser console for JavaScript errors
- Use `try-except` blocks for error handling
- Add logging for complex operations

## 📞 Getting Help

- Check existing [Issues](https://github.com/YOUR_USERNAME/sales-dashboard-python/issues)
- Review [README.md](README.md) for basic usage
- Search [Streamlit documentation](https://docs.streamlit.io/)
- Search [Plotly documentation](https://plotly.com/python/)

## 🎉 Recognition

Contributors will be acknowledged in the project README!

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Thank you for contributing!** 🚀
