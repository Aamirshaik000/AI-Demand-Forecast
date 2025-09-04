# AI Demand Forecasting 

## Overview
End-to-end demand forecasting pipeline:
- Data ingestion & preprocessing
- Naive baseline (seasonal-naive)
- Feature engineering (lags, rolling stats)
- Prophet model training
- Rolling-origin backtest (MAPE, MAE, Bias)
- Forecast generation & charts

## How to Run
```bash
make setup
make run
```

## Outputs
- Forecasts: `reports/forecasts.csv`
- Backtest metrics: `reports/backtest_metrics.csv`
- Charts: `dashboards/exports/`
# AI-Demand-Forecast
