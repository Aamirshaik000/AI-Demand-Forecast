import pandas as pd
from prophet import Prophet
from pathlib import Path
import joblib  # <--- import joblib

# Load and prepare data
df = pd.read_csv("data/processed/features.csv", parse_dates=["date"])
train = df.rename(columns={"date": "ds", "sales": "y"})[["ds", "y"]]

# Train model
model = Prophet()
model.fit(train)

# Create reports folder if it doesn't exist
Path("reports").mkdir(exist_ok=True)

# Save the model using joblib
joblib.dump(model, "reports/prophet_model.pkl")

print("Prophet model trained and saved to reports/prophet_model.pkl")
