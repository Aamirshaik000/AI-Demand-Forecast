setup:
	python3 -m venv .venv && . .venv/bin/activate && pip install -U pip setuptools wheel && pip install -r requirements.txt

run: etl features train evaluate forecast plots

etl:
	python src/etl/ingest.py

features:
	python src/features/build_features.py

train:
	python src/models/train.py

evaluate:
	python src/evaluate/backtest.py

forecast:
	python src/models/forecast.py

plots:
	python src/evaluate/plots.py
