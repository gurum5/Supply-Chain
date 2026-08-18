"""
Uses the forecasted demand (from forecast.py) to calculate:
- Safety stock (buffer for demand variability)
- Reorder point (inventory level that triggers a new order)
- A simple order recommendation

Run: python src/inventory_optimization.py
(Run forecast.py first — this reads outputs/forecast_summary.txt)
"""
import os

# --- Inputs you'd normally get from supply chain / procurement ---
LEAD_TIME_DAYS = 7          # time between placing an order and receiving it
SERVICE_LEVEL_Z = 1.65      # z-score for ~95% service level (chance of not stocking out)
CURRENT_ON_HAND = 120       # units currently in inventory (example)

# --- Load forecasted demand stats ---
summary_path = "outputs/forecast_summary.txt"
if not os.path.exists(summary_path):
    raise SystemExit("Run src/forecast.py first to generate outputs/forecast_summary.txt")

with open(summary_path) as f:
    avg_daily_demand = float(f.readline())
    std_daily_demand = float(f.readline())

# --- Core supply chain formulas ---
# Safety stock = Z * std_dev_of_demand * sqrt(lead_time)
safety_stock = SERVICE_LEVEL_Z * std_daily_demand * (LEAD_TIME_DAYS ** 0.5)

# Reorder point = (avg daily demand * lead time) + safety stock
reorder_point = (avg_daily_demand * LEAD_TIME_DAYS) + safety_stock

print("=== Inventory Optimization ===")
print(f"Forecasted avg daily demand: {avg_daily_demand:.1f} units")
print(f"Forecast std dev (demand variability): {std_daily_demand:.1f} units")
print(f"Lead time: {LEAD_TIME_DAYS} days")
print(f"Target service level: ~95% (z={SERVICE_LEVEL_Z})")
print()
print(f"Safety stock:   {safety_stock:.0f} units")
print(f"Reorder point:  {reorder_point:.0f} units")
print()
print(f"Current on-hand inventory: {CURRENT_ON_HAND} units")

if CURRENT_ON_HAND <= reorder_point:
    order_qty = reorder_point + (avg_daily_demand * 14) - CURRENT_ON_HAND  # order up to ~2 more weeks of cover
    print(f"⚠️  On-hand is AT/BELOW reorder point — place an order.")
    print(f"    Suggested order quantity: {max(order_qty, 0):.0f} units")
else:
    print("✅ On-hand inventory is above the reorder point — no order needed yet.")
