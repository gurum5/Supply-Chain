"""
Forecasts demand for a single store/item combination using a simple
linear-trend + day-of-week model (easy to explain in an interview, no
black-box libraries required).

Run: python src/forecast.py
Reads: data/sales.csv
Writes: outputs/forecast_store1_item1.png, outputs/forecast_results.csv
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error
import os

os.makedirs("outputs", exist_ok=True)

STORE = 1
ITEM = 1
FORECAST_DAYS = 30

df = pd.read_csv("data/sales.csv", parse_dates=["date"])
series = df[(df["store"] == STORE) & (df["item"] == ITEM)].sort_values("date").reset_index(drop=True)

# Feature engineering: day index (trend) + day-of-week dummies (seasonality)
series["day_index"] = np.arange(len(series))
series["dow"] = series["date"].dt.dayofweek
dow_dummies = pd.get_dummies(series["dow"], prefix="dow", drop_first=True)
X = pd.concat([series[["day_index"]], dow_dummies], axis=1)
y = series["sales"]

# Train/test split: hold out the last FORECAST_DAYS as a test set
split = len(series) - FORECAST_DAYS
X_train, X_test = X.iloc[:split], X.iloc[split:]
y_train, y_test = y.iloc[:split], y.iloc[split:]

model = LinearRegression()
model.fit(X_train, y_train)
preds = model.predict(X_test)
preds = np.clip(preds, 0, None)

mae = mean_absolute_error(y_test, preds)
rmse = mean_squared_error(y_test, preds) ** 0.5
print(f"Store {STORE}, Item {ITEM} — holdout evaluation ({FORECAST_DAYS} days)")
print(f"MAE:  {mae:.2f} units/day")
print(f"RMSE: {rmse:.2f} units/day")
print(f"Average actual demand: {y_test.mean():.2f} units/day")

# Save results
results = series.iloc[split:][["date"]].copy()
results["actual_sales"] = y_test.values
results["predicted_sales"] = preds
results.to_csv("outputs/forecast_results.csv", index=False)

plt.figure(figsize=(10, 4))
plt.plot(series["date"].iloc[split - 60:], series["sales"].iloc[split - 60:], label="Actual", linewidth=1)
plt.plot(results["date"], results["predicted_sales"], label="Forecast", linewidth=1.5, linestyle="--")
plt.axvline(series["date"].iloc[split], color="gray", linestyle=":", label="Forecast start")
plt.title(f"Demand Forecast — Store {STORE}, Item {ITEM}")
plt.xlabel("Date")
plt.ylabel("Units Sold")
plt.legend()
plt.tight_layout()
plt.savefig(f"outputs/forecast_store{STORE}_item{ITEM}.png", dpi=120)
plt.close()

print("\nSaved outputs/forecast_results.csv and forecast chart to outputs/")

# Also save the average forecasted daily demand for use in inventory_optimization.py
avg_forecast_demand = results["predicted_sales"].mean()
std_forecast_demand = results["predicted_sales"].std()
with open("outputs/forecast_summary.txt", "w") as f:
    f.write(f"{avg_forecast_demand}\n{std_forecast_demand}\n")
