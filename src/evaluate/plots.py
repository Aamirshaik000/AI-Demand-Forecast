import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load forecast data
df = pd.read_csv("reports/forecasts.csv", parse_dates=["ds"])

# Create plot
plt.figure(figsize=(12,6))
plt.plot(df["ds"], df["yhat"], label="Forecast", color="red", linewidth=2)
if "y" in df.columns:
    plt.plot(df["ds"], df["y"], label="Actual", color="blue", linewidth=2)
plt.fill_between(df["ds"], df["yhat_lower"], df["yhat_upper"], color="blue", alpha=0.2, label="Confidence Interval")

# Titles and labels
plt.title("Sales Forecast vs Actuals", fontsize=16)
plt.xlabel("Date", fontsize=12)
plt.ylabel("Sales", fontsize=12)
plt.grid(True, alpha=0.3)
plt.legend()

# Save plot
Path("dashboards/exports").mkdir(parents=True, exist_ok=True)
plt.savefig("dashboards/exports/forecast.png", bbox_inches="tight", dpi=300)
plt.close()  # Close plot to avoid display in non-interactive environments
print("Forecast plot saved to dashboards/exports/forecast.png")
