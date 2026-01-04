# GitHub Deployment Guide

This guide will help you push your Sales Dashboard project to GitHub.

## Prerequisites

- Git installed on your system
- GitHub account created
- Repository created on GitHub (empty, no README or .gitignore)

## Step-by-Step Deployment

### 1. Initialize Git Repository

```bash
cd sales-dashboard-python
git init
```

### 2. Add All Files

```bash
git add .
```

### 3. Create Initial Commit

```bash
git commit -m "Initial commit: Sales Analytics Dashboard

- Complete sales dashboard with Python and Streamlit
- Multiple chart components (sales, category, regional analysis)
- Mock data generator for 2022-2024
- Comprehensive documentation and setup scripts
"
```

### 4. Add Remote Repository

Replace `YOUR_USERNAME` with your GitHub username:

```bash
git remote add origin https://github.com/YOUR_USERNAME/sales-dashboard-python.git
```

### 5. Push to GitHub

```bash
git branch -M main
git push -u origin main
```

## Create Repository on GitHub

If you haven't created the repository yet:

1. Go to [GitHub](https://github.com)
2. Click the `+` icon in the top right corner
3. Select "New repository"
4. Name it: `sales-dashboard-python`
5. Keep it **Public** (or Private if preferred)
6. **DO NOT** initialize with README, .gitignore, or license
7. Click "Create repository"
8. Follow the commands shown on the resulting page

## Verify Your Push

After pushing, visit:
```
https://github.com/YOUR_USERNAME/sales-dashboard-python
```

You should see all your files listed!

## Optional: Add Repository Description

On your GitHub repository page:
1. Click "About" (gear icon)
2. Add description: "Comprehensive sales analytics dashboard built with Python, Streamlit, and Plotly"
3. Add topics: `python`, `streamlit`, `plotly`, `dashboard`, `data-visualization`, `analytics`
4. Save changes

## Updating Your Repository

After making changes:

```bash
git add .
git commit -m "Description of your changes"
git push
```

## Troubleshooting

### Authentication Issues

If you encounter authentication issues:

1. **Using HTTPS**: Use a Personal Access Token (PAT) instead of password
   - Go to GitHub Settings → Developer settings → Personal access tokens
   - Generate new token with `repo` scope
   - Use the token as your password

2. **Using SSH**: Set up SSH keys
   ```bash
   ssh-keygen -t ed25519 -C "your_email@example.com"
   # Add the public key to GitHub
   ```

### Large Files Warning

If you get warnings about large files:
- Ensure `.gitignore` is properly excluding data files
- CSV files in the `data/` directory should not be pushed
- Users should generate their own data using `python data_generator.py`

## Repository Settings

### Protecting Main Branch

1. Go to Settings → Branches
2. Add rule for `main` branch
3. Enable "Require pull request reviews before merging"

### Enabling GitHub Pages (Optional)

If you want to add documentation:
1. Create `docs/` folder with markdown files
2. Go to Settings → Pages
3. Select source branch and `/docs` folder

## Cloning Your Repository

Others can now clone your repository:

```bash
git clone https://github.com/YOUR_USERNAME/sales-dashboard-python.git
cd sales-dashboard-python
python setup.py
```

---

**Happy coding! 🚀**
