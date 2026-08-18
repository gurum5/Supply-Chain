# Supply Chain Demand Forecasting & Inventory Optimization

An end-to-end project that forecasts product demand and uses the forecast to drive supply chain decisions — safety stock and reorder points — rather than stopping at the model.

**Stack:** Python, pandas, scikit-learn, matplotlib

## Summary

- Built a demand forecasting model (trend + day-of-week seasonality) for a multi-store, multi-item sales dataset
- Achieved **MAE of 4.24 units/day** against an average daily demand of ~60 units (~7% error) on a 30-day holdout
- Translated the forecast into an actionable inventory policy: safety stock and reorder point, using standard supply chain formulas
- Structured around the schema of Kaggle's [Store Item Demand Forecasting Challenge](https://www.kaggle.com/c/demand-forecasting-kernels-only), so real data can be swapped in without touching the code

## Results

**Demand forecast vs. actuals** (Store 1, Item 1, 30-day holdout):

![Forecast chart](assets/forecast_chart.png)

**Overall demand trend** across all stores and items — shows the yearly and weekly seasonality the model accounts for:

![Daily sales trend](assets/daily_sales_trend.png)

**Inventory recommendation** produced from the forecast:

| Metric | Value |
|---|---|
| Forecasted avg daily demand | 57.1 units |
| Demand variability (std dev) | 5.1 units |
| Lead time | 7 days |
| Target service level | ~95% |
| Safety stock | 22 units |
| Reorder point | 422 units |

## Why this project

Built to connect a supply chain background (UW Foster, operations concentration; 3 years running a business with full P&L ownership) with hands-on data science — forecasting demand is only useful if it changes an inventory decision, so this project carries the model through to that decision rather than stopping at accuracy metrics.

## Project structure

```
supply-chain-demand-forecasting/
├── README.md
├── requirements.txt
├── assets/                   # chart images used in this README
├── data/                     # generated/downloaded CSVs land here (gitignored)
├── notebooks/
│   └── 01_walkthrough.ipynb  # guided, cell-by-cell version of the pipeline
├── src/
│   ├── generate_data.py      # creates a realistic synthetic dataset
│   ├── eda.py                 # exploratory analysis + charts
│   ├── forecast.py            # demand forecasting model
│   └── inventory_optimization.py  # safety stock & reorder point calc
└── outputs/                  # charts and result CSVs land here (gitignored)
```

## How the forecast works

A linear regression predicts daily sales using two kinds of features:
- **Trend** — a day-index term that captures the slow, steady growth in demand over time
- **Seasonality** — day-of-week dummy variables that capture the weekend sales bump

This is a deliberately simple, explainable model rather than a black box — good for a portfolio project because every input to the prediction can be described in plain language.

## How the inventory numbers work

- **Safety stock** = z-score × demand std dev × √(lead time) — the buffer that protects against demand variability during the time it takes a new order to arrive
- **Reorder point** = (avg daily demand × lead time) + safety stock — the on-hand inventory level that should trigger a new order

## Setup (step-by-step)

1. **Install Python 3.10+** if you don't have it: https://www.python.org/downloads/
2. **Create a virtual environment:**
   ```bash
   cd supply-chain-demand-forecasting
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the pipeline:**
   ```bash
   python src/generate_data.py
   python src/eda.py
   python src/forecast.py
   python src/inventory_optimization.py
   ```
   Or open `notebooks/01_walkthrough.ipynb` in Jupyter to run everything cell-by-cell with explanations:
   ```bash
   pip install jupyter
   jupyter notebook notebooks/01_walkthrough.ipynb
   ```

## Using real data instead of synthetic data

Download the Kaggle "Store Item Demand Forecasting Challenge" dataset (`train.csv`) and place it at `data/sales.csv` with columns `date, store, item, sales` — the scripts will use it as-is, since the schema matches.

## Pushing this to GitHub

```bash
git add .
git commit -m "Initial commit: supply chain demand forecasting project"
git branch -M main
git remote add origin https://github.com/<your-username>/supply-chain-demand-forecasting.git
git push -u origin main
```
(Create the empty repo on GitHub.com first — click "New repository", don't initialize it with a README since you already have one.)
