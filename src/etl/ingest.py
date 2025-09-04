import pandas as pd

# path to your real dataset
input_path = "data/raw/sales.csv"
output_path = "data/processed/new_sales.csv"  

# load your dataset
df = pd.read_csv(input_path, parse_dates=["date"])

# ensure column names match what pipeline expects
df = df.rename(columns={"Sales": "sales", "Date": "date"})  
df = df[["date", "sales"]].sort_values("date")

# save standardized version
df.to_csv(output_path, index=False)
print(f"Real sales data saved to {output_path}")
