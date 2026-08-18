"""
Generates a synthetic daily sales dataset that mirrors the schema of
Kaggle's "Store Item Demand Forecasting Challenge" (date, store, item, sales).

Includes realistic patterns a real dataset would have:
- yearly seasonality (higher sales in Nov/Dec)
- weekly seasonality (higher sales on weekends)
- an overall upward trend
- random noise
- different baseline demand per store/item combo

Run: python src/generate_data.py
Output: data/sales.csv
"""
import numpy as np
import pandas as pd
import os

np.random.seed(42)

N_STORES = 3
N_ITEMS = 5
START_DATE = "2022-01-01"
END_DATE = "2024-12-31"

dates = pd.date_range(START_DATE, END_DATE, freq="D")

rows = []
for store in range(1, N_STORES + 1):
    for item in range(1, N_ITEMS + 1):
        base_demand = np.random.uniform(15, 60)          # baseline daily units
        trend = np.linspace(0, np.random.uniform(5, 15), len(dates))  # slow growth
        weekly = 1 + 0.25 * (dates.dayofweek >= 5)        # weekend bump
        yearly = 1 + 0.35 * np.sin(2 * np.pi * (dates.dayofyear - 300) / 365) ** 2
        noise = np.random.normal(0, base_demand * 0.12, len(dates))

        sales = (base_demand + trend) * weekly * yearly + noise
        sales = np.clip(sales, 0, None).round().astype(int)

        for d, s in zip(dates, sales):
            rows.append((d.strftime("%Y-%m-%d"), store, item, s))

df = pd.DataFrame(rows, columns=["date", "store", "item", "sales"])

os.makedirs("data", exist_ok=True)
out_path = os.path.join("data", "sales.csv")
df.to_csv(out_path, index=False)

print(f"Generated {len(df):,} rows across {N_STORES} stores x {N_ITEMS} items.")
print(f"Saved to {out_path}")
print(df.head())
