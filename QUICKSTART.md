# 🚀 Quick Start Guide

Get the Sales Analytics Dashboard running in 5 minutes!

## One-Command Setup

```bash
python setup.py
```

This will:
- ✅ Check Python version
- ✅ Install all dependencies
- ✅ Generate mock sales data
- ✅ Verify the setup

## Manual Setup (Alternative)

If you prefer to set up manually:

### 1. Install Dependencies (1 minute)
```bash
pip install -r requirements.txt
```

### 2. Generate Data (30 seconds)
```bash
python data_generator.py
```

### 3. Run Dashboard (Immediate)
```bash
streamlit run dashboard.py
```

## What You'll See

The dashboard will open at `http://localhost:8501` with:

- 📊 **Key Metrics**: Total sales, profit, orders, and average order value
- 📈 **Sales Overview**: Multi-year comparison charts
- 📦 **Category Analysis**: Sales distribution by product category
- 🌍 **Regional Performance**: Geographic sales breakdown
- 🏆 **Top Products**: Best-selling items ranking

## Available Years

Toggle between data for:
- 2022 (1,000 orders)
- 2023 (1,000 orders)
- 2024 (1,000 orders)

## Quick Navigation

Use the sidebar to:
- Select different years
- View quick stats
- Navigate the dashboard

## Troubleshooting

### Dashboard won't start?
```bash
# Check if port is available
streamlit run dashboard.py --server.port 8502
```

### Missing data?
```bash
# Regenerate data
python data_generator.py
```

### Module errors?
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

## Next Steps

1. **Explore the Dashboard**: Click through all the charts and filters
2. **Check the README**: Read [README.md](README.md) for detailed documentation
3. **Customize**: Modify `data_generator.py` to change data patterns
4. **Extend**: Add new chart components in `components/` directory

## Need Help?

- 📖 Read the full [README.md](README.md)
- 🤝 Check [CONTRIBUTING.md](CONTRIBUTING.md) for development guide
- 🚀 See [DEPLOYMENT.md](DEPLOYMENT.md) for GitHub deployment

---

**Enjoy analyzing your sales data!** 📊
