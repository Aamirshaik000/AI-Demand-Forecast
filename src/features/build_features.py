import pandas as pd

df = pd.read_csv("data/raw/sales.csv", parse_dates=["date"])
df["lag_7"] = df["sales"].shift(7)
df["rolling_mean_7"] = df["sales"].rolling(7).mean()
df.dropna(inplace=True)
df.to_csv("data/processed/features.csv", index=False)
print("Features saved to data/processed/features.csv")
