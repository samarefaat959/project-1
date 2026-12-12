# Project 1 — Sample Superstore Sales Analysis

A descriptive analysis of the Sample Superstore retail dataset (2014–2017). The analysis covers sales and profit trends, product categories, sub-categories, regions, customer segments, and order profitability.

## Dataset
- 9,994 order-line records
- 21 columns
- Source: Kaggle, Sample - Superstore.csv

## Project deliverables
- `Superstore_Full_Analysis.xlsx` — KPI summary, analysis tables, charts, and cleaned data.
- `Superstore_Interactive_Dashboard.html` — interactive browser dashboard.
- `report/Analysis_Report.md` — written analysis and conclusion.
- `data/` — cleaned data and aggregated analysis tables.
- `charts/` — exported visualizations.
- `visualize.py` — script to regenerate the charts.
- `GITHUB_COMMANDS.md` — Git workflow used for this project.

## Main findings
- Total sales: $2,297,200.86
- Total profit: $286,397.02
- Profit margin: 12.47%
- 5,009 distinct orders and 793 unique customers
- 1,022 orders have negative total profit
- Technology leads category sales and profit; West leads regional sales and profit; Tables has the largest sub-category loss.

## Run the chart script
Install dependencies with `pip install -r requirements.txt`, then run `python visualize.py`.

All calculations are based on the original 9,994 rows supplied for this project. The results are descriptive and do not establish causation.
