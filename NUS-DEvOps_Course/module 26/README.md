# AI-Powered Infrastructure Monitoring

A lightweight Streamlit AIOps demonstration that detects abnormal CPU/network behaviour with Isolation Forest and forecasts storage utilisation with Linear Regression.

## Project files

- `anomaly_detector.py` — telemetry generation, anomaly detection, and chart
- `forecasting_engine.py` — storage history, regression forecast, and chart
- `app.py` — Streamlit monitoring dashboard
- `infrastructure_telemetry.csv` and `storage_usage.csv` — reproducible sample datasets
- `screenshots/` — assignment screenshots

## Setup

Python 3.9 or newer is required.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run the dashboard

```bash
streamlit run app.py
```

Open the local URL printed by Streamlit (normally `http://localhost:8501`).

## Generate standalone charts

```bash
mkdir -p screenshots
python anomaly_detector.py
python forecasting_engine.py
```

The synthetic datasets are created automatically on first run. Each run uses the same random seed, so the results are reproducible.
