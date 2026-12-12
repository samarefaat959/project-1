# Git & GitHub — Project 1 Practical

Run these commands in the VS Code terminal from this project folder.

## First upload
```bash
git init
git status
git add .
git status
git commit -m "Initial commit: add Superstore sales analysis"
```
Create an empty repository on GitHub and copy its HTTPS URL:
```bash
git remote add origin YOUR-REPOSITORY-URL
git branch -M main
git push -u origin main
```

## Later updates
```bash
git status
git add .
git commit -m "Add sales analysis charts"
git push
```

To receive the latest shared changes:
```bash
git pull origin main
```

## Branching practice
```bash
git checkout -b feature/sales-dashboard
git add .
git commit -m "Add regional and category charts"
git push -u origin feature/sales-dashboard
```
Then open a Pull Request on GitHub and request a review before merging.

## Git identity (only if Git asks)
```bash
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

Replace the repository URL and identity details with your own. Never upload passwords, API keys, or `.env` files.
