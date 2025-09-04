import pandas as pd
from prophet import Prophet
from pathlib import Path
import joblib

df = pd.read_csv("data/processed/features.csv", parse_dates=["date"])
train = df.rename(columns={"date": "ds", "sales": "y"})[["ds", "y"]]

model = Prophet()
model.fit(train)

future = model.make_future_dataframe(periods=14)
forecast = model.predict(future)

Path("reports").mkdir(exist_ok=True)
forecast.to_csv("reports/forecasts.csv", index=False)
print("Forecasts saved to reports/forecasts.csv")
