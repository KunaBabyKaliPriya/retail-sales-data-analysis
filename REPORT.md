# Retail Sales — Data Cleaning & Visualization Project

**Prepared by:** Baby Kali Priya  Data Analyst Intern  
**Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn  
**Deliverable:** End-to-end cleaning, EDA, dashboard, and insights

---

## 1. Objective
Transform a raw, inconsistent retail sales export into a clean analytical
dataset, surface the key drivers of revenue and profit, and present the
findings in a dashboard-style report that a business stakeholder can act on.

## 2. Dataset Description
- **Source file:** `data/raw_sales.csv`
- **Records (raw):** 2,040
- **Records (clean):** 1,944
- **Period covered:** 2021-01-01 → 2024-12-31
- **Fields:** Order ID, Order Date, Region, Segment, Category, Sub-Category,
  Quantity, Unit Price, Discount, Sales, Profit, Customer Age.

## 3. Data Cleaning Process
| Step | Action | Result |
|------|--------|--------|
| Column names | Stripped, lowercased, snake_case | 12 standardized columns |
| Data types | `unit_price` cleaned from `$` strings → float; `order_date` → datetime; `customer_age` → int | Type-safe analytics |
| Duplicates | `df.drop_duplicates()` | **36 removed** |
| Missing `order_date` | Dropped (cannot impute transactions) | minimal loss |
| Missing `region` | Filled with `"Unknown"` | preserves rows |
| Missing `profit` | Imputed as `sales × median margin` | 60 filled |
| Missing `customer_age` | Median imputation | clean integer column |
| Region text | Normalized casing (`north`, `SOUTH` → `North`, `South`) | consistent grouping |
| Outliers in `sales` | IQR rule (3×IQR) — capped, not dropped | **25 capped** |

Cleaned file written to `data/clean_sales.csv`.

## 4. Exploratory Data Analysis (EDA)
**Headline metrics**
- Total sales: **$1,006,086**
- Total profit: **$112,572**
- Average order value: **$517.53**
- Average profit margin: **12.1%**

**Distribution** — Order-level sales are right-skewed; most orders are small,
a long tail drives a meaningful share of revenue (see `02_hist_sales_distribution.png`).

**Correlation** — `quantity`, `unit_price` and `sales` are the strongest
positive drivers of revenue. `discount` shows a **negative** relationship
with `profit_margin` (see `04_heatmap_correlation.png`).

**Trend** — Monthly revenue shows clear seasonality with Q4 peaks consistent
with holiday demand (see `07_trend_monthly_sales.png`).

## 5. Visualizations
All charts are in `visualizations/`:
- `00_dashboard.png` — Executive dashboard (one-page summary)
- `01_bar_sales_by_category.png`
- `02_hist_sales_distribution.png`
- `03_box_profit_by_category.png`
- `04_heatmap_correlation.png`
- `05_scatter_discount_vs_profit.png`
- `06_pie_segment_share.png`
- `07_trend_monthly_sales.png`
- `08_region_sales_vs_profit.png`

## 6. Key Insights
1. **Furniture** is the top-selling category, contributing the largest share of total revenue.
2. **South** is the most profitable region; **Unknown** trails and needs review.
3. Orders with **discount ≥ 30%** average only **$53.23** in profit — heavy discounting erodes margin.
4. Year-on-year sales: 2021=$253,497, 2022=$264,143, 2023=$256,557, 2024=$231,889.
5. The **Consumer** segment dominates sales share, but Corporate orders tend to be larger per transaction.

## 7. Data Quality Issues Found
- Inconsistent region labels (`north`, `SOUTH`, blanks).
- `unit_price` partially stored as currency strings (`$120.5`).
- 36 duplicate order rows.
- ~3% missing `order_date`, ~5% missing `customer_age`, ~3% missing `profit`.
- 25 extreme `sales` values (likely data-entry errors).

## 8. Recommendations
1. **Standardize data entry** — enforce a controlled vocabulary for `region` and a numeric type for `unit_price` at the source system.
2. **Discount governance** — cap automatic discounts at 20% unless approved; anything ≥ 30% should require a margin check.
3. **Double-down on Furniture** — allocate more marketing spend to the best-performing category, especially in Q4.
4. **Investigate Unknown** — diagnose whether the gap is pricing, product mix, or logistics cost.
5. **Add validation rules** — reject orders with missing `order_date` and flag any single-line sale outside the 3×IQR band for manual review.

## 9. Conclusion
The raw export contained typical real-world issues — inconsistent text,
mixed types, duplicates, missing values, and outliers. After a reproducible
cleaning pipeline (~36 duplicates removed,
25 outliers capped, missing values imputed
with business-aware rules), the dataset became a reliable basis for
decision-making. The EDA shows a healthy, seasonal business led by
**Furniture** in the **South** region, with discounting as the
single biggest controllable threat to margin. Implementing the
recommendations above is expected to lift overall profit margin without
requiring additional revenue.

---
*End of report.*
