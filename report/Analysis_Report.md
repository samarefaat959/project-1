# Sample Superstore — Data Analysis Report

## 1. Introduction
This project analyzes the Sample Superstore dataset to understand sales and profitability across time, product categories, customer segments, and geographic regions.

## 2. Dataset Overview
- Records: 9,994
- Columns: 21
- Date range: 2014-01-03 to 2017-12-30
- Orders: 5,009
- Unique customers: 793
- Missing values: 0

## 3. Key Performance Indicators
| KPI | Result |
|---|---:|
| Total Sales | $2,297,200.86 |
| Total Profit | $286,397.02 |
| Profit Margin | 12.47% |
| Orders | 5,009 |
| Customers | 793 |
| Units Sold | 37,873 |
| Loss-making Orders | 1,022 |
| Average Order Value | $458.61 |

## 4. Analysis and Findings
### Sales over time
Sales increased from $484,247.50 in 2014 to $733,215.26 in 2017. 2017 had the highest annual sales.

### Product categories
Technology generated the highest sales ($836,154.03) and profit ($145,454.95). Furniture generated the lowest profit among the three categories.

### Sub-categories
Tables had the largest total loss ($-17,725.48). Bookcases and Supplies also had negative total profit.

### Regions
West recorded the highest sales ($725,457.82) and profit ($108,418.45).

### Customer segments
Consumer generated the highest sales ($1,161,401.34).

### Order profitability
1,022 orders have negative total profit out of 5,009 distinct orders.

## 5. Conclusion
The dataset shows growth in annual sales over the period, with Technology and the West region leading in sales and profit. Tables is the clearest sub-category loss area in these results. A useful next step would be to review discounts, pricing, and costs for loss-making products and orders.

## 6. Method
All results were calculated directly from the 9,994 rows in the supplied CSV. Sales and profit were aggregated by the relevant dimensions. Profit margin is calculated as total profit divided by total sales.

## 7. Source
Sample - Superstore.csv — Kaggle dataset downloaded and supplied for this project.
