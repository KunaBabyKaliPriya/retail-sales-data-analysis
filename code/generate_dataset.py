"""Generate a realistic but intentionally 'dirty' retail sales dataset."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
N = 2000

regions = ["North", "South", "East", "West", "north", "SOUTH", None]
categories = ["Furniture", "Technology", "Office Supplies"]
sub_cats = {
    "Furniture": ["Chairs", "Tables", "Bookcases"],
    "Technology": ["Phones", "Laptops", "Accessories"],
    "Office Supplies": ["Paper", "Binders", "Pens"],
}
segments = ["Consumer", "Corporate", "Home Office"]

dates = pd.date_range("2021-01-01", "2024-12-31", freq="D")

rows = []
for i in range(N):
    cat = rng.choice(categories)
    sub = rng.choice(sub_cats[cat])
    region = rng.choice(regions, p=[0.22, 0.22, 0.2, 0.2, 0.05, 0.05, 0.06])
    seg = rng.choice(segments)
    date = rng.choice(dates)
    qty = int(rng.integers(1, 10))
    unit_price = round(float(rng.gamma(2.0, 60)), 2)
    discount = round(float(rng.choice([0, 0, 0.1, 0.15, 0.2, 0.3])), 2)
    sales = round(qty * unit_price * (1 - discount), 2)
    profit = round(sales * float(rng.normal(0.12, 0.18)), 2)
    rows.append({
        "Order ID": f"ORD-{10000+i}",
        "Order Date": str(pd.Timestamp(date).date()) if rng.random() > 0.03 else None,
        "Region": region,
        "Segment": seg,
        "Category": cat,
        "Sub-Category": sub,
        "Quantity": qty,
        "Unit Price": unit_price,
        "Discount": discount,
        "Sales": sales,
        "Profit": profit,
        "Customer Age": int(rng.integers(18, 75)) if rng.random() > 0.05 else None,
    })

df = pd.DataFrame(rows)

# Inject dirt: duplicates
df = pd.concat([df, df.sample(40, random_state=1)], ignore_index=True)

# Outliers
idx = rng.choice(df.index, 8, replace=False)
df.loc[idx, "Sales"] = df.loc[idx, "Sales"] * 25

# Wrong dtype: store some prices as strings with $ (cast column to object first)
df["Unit Price"] = df["Unit Price"].astype(object)
mask = rng.choice(df.index, 50, replace=False)
df.loc[mask, "Unit Price"] = df.loc[mask, "Unit Price"].apply(lambda x: f"${x}")

# Missing profit
miss = rng.choice(df.index, 60, replace=False)
df.loc[miss, "Profit"] = np.nan

df.to_csv("/mnt/documents/data_analysis_project/data/raw_sales.csv", index=False)
print("Saved:", df.shape)
print(df.head())
