from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).parent
monthly = pd.read_csv(ROOT / "data" / "monthly_trend.csv", parse_dates=["Month"])
category = pd.read_csv(ROOT / "data" / "category_performance.csv")
subcategory = pd.read_csv(ROOT / "data" / "subcategory_performance.csv")
region = pd.read_csv(ROOT / "data" / "region_performance.csv")

(ROOT / "charts").mkdir(exist_ok=True)

def bar(x, y, title, ylabel, filename):
    plt.figure(figsize=(9, 5))
    plt.bar(x, y)
    plt.title(title)
    plt.ylabel(ylabel)
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(ROOT / "charts" / filename, dpi=180)
    plt.close()

bar(category["Category"], category["Sales"], "Sales by Category", "Sales (USD)", "sales_by_category.png")
bar(category["Category"], category["Profit"], "Profit by Category", "Profit (USD)", "profit_by_category.png")
sorted_sub = subcategory.sort_values("Profit")
bar(sorted_sub["Sub-Category"], sorted_sub["Profit"], "Profit by Sub-Category", "Profit (USD)", "profit_by_subcategory.png")
bar(region["Region"], region["Sales"], "Sales by Region", "Sales (USD)", "sales_by_region.png")

plt.figure(figsize=(10, 5))
plt.plot(monthly["Month"], monthly["Sales"], marker="o", markersize=2)
plt.title("Monthly Sales Trend")
plt.ylabel("Sales (USD)")
plt.tight_layout()
plt.savefig(ROOT / "charts" / "monthly_sales_trend.png", dpi=180)
plt.close()
print("Charts regenerated.")
