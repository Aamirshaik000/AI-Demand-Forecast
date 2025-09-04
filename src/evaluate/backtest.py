import pandas as pd
from sklearn.metrics import mean_absolute_error
from pathlib import Path

df = pd.read_csv("data/processed/features.csv", parse_dates=["date"])

# Naive baseline = last week's sales
df["baseline"] = df["sales"].shift(7)
df.dropna(inplace=True)

mae = mean_absolute_error(df["sales"], df["baseline"])
metrics = pd.DataFrame({"metric": ["MAE"], "value": [mae]})
Path("reports").mkdir(exist_ok=True)
metrics.to_csv("reports/backtest_metrics.csv", index=False)
print("Backtest metrics saved to reports/backtest_metrics.csv")
