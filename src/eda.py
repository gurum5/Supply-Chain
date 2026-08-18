"""
Exploratory data analysis on the sales dataset.
Run: python src/eda.py
Reads: data/sales.csv
Writes: outputs/*.png
"""
import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("outputs", exist_ok=True)

df = pd.read_csv("data/sales.csv", parse_dates=["date"])

print("Rows:", len(df))
print("Date range:", df["date"].min(), "to", df["date"].max())
print("Stores:", sorted(df["store"].unique()))
print("Items:", sorted(df["item"].unique()))
print("\nSummary stats:\n", df["sales"].describe())

# 1. Overall daily sales trend (all stores/items combined)
daily_total = df.groupby("date")["sales"].sum()
plt.figure(figsize=(12, 4))
plt.plot(daily_total.index, daily_total.values, linewidth=0.8)
plt.title("Total Daily Sales — All Stores & Items")
plt.xlabel("Date")
plt.ylabel("Units Sold")
plt.tight_layout()
plt.savefig("outputs/01_daily_sales_trend.png", dpi=120)
plt.close()

# 2. Average sales by day of week
df["day_of_week"] = df["date"].dt.day_name()
order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
dow = df.groupby("day_of_week")["sales"].mean().reindex(order)
plt.figure(figsize=(8, 4))
dow.plot(kind="bar", color="steelblue")
plt.title("Average Sales by Day of Week")
plt.ylabel("Avg Units Sold")
plt.tight_layout()
plt.savefig("outputs/02_sales_by_day_of_week.png", dpi=120)
plt.close()

# 3. Sales by store
by_store = df.groupby("store")["sales"].sum()
plt.figure(figsize=(6, 4))
by_store.plot(kind="bar", color="darkorange")
plt.title("Total Sales by Store")
plt.ylabel("Units Sold")
plt.tight_layout()
plt.savefig("outputs/03_sales_by_store.png", dpi=120)
plt.close()

# 4. Sales by item
by_item = df.groupby("item")["sales"].sum()
plt.figure(figsize=(6, 4))
by_item.plot(kind="bar", color="seagreen")
plt.title("Total Sales by Item")
plt.ylabel("Units Sold")
plt.tight_layout()
plt.savefig("outputs/04_sales_by_item.png", dpi=120)
plt.close()

print("\nSaved 4 charts to outputs/")
