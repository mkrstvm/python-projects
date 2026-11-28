"""Storage capacity forecasting using linear regression."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression


STORAGE_FILE = Path(__file__).with_name("storage_usage.csv")


def generate_storage_history(days: int = 180, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    timestamps = pd.date_range("2026-01-01", periods=days, freq="D")
    usage = np.clip(58 + 0.12 * np.arange(days) + rng.normal(0, 0.8, days), 0, 100)
    usage[120:] += np.linspace(0.2, 3.0, days - 120)
    usage = np.clip(usage, 0, 100)
    data = pd.DataFrame({"timestamp": timestamps, "storage_usage": usage})
    data.to_csv(STORAGE_FILE, index=False)
    return data


def load_storage_history() -> pd.DataFrame:
    if not STORAGE_FILE.exists():
        generate_storage_history()
    return pd.read_csv(STORAGE_FILE, parse_dates=["timestamp"])


def forecast_storage(data: pd.DataFrame, horizon_days: int = 30):
    data = data.sort_values("timestamp").copy()
    data["day_index"] = np.arange(len(data))
    model = LinearRegression()
    model.fit(data[["day_index"]], data["storage_usage"])

    future_index = np.arange(len(data), len(data) + horizon_days).reshape(-1, 1)
    future_frame = pd.DataFrame(future_index, columns=["day_index"])
    forecast_values = np.clip(model.predict(future_frame), 0, 100)
    future_dates = pd.date_range(data["timestamp"].iloc[-1] + pd.Timedelta(days=1), periods=horizon_days)
    forecast = pd.DataFrame({"timestamp": future_dates, "forecast_usage": forecast_values})
    return model, forecast


def plot_forecast(data: pd.DataFrame, forecast: pd.DataFrame, output_file: str | None = None) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(data["timestamp"], data["storage_usage"], label="Historical usage", color="#377DFF")
    ax.plot(forecast["timestamp"], forecast["forecast_usage"], label="30-day forecast",
            color="#16A34A", linewidth=2)
    ax.axhline(85, color="#E53935", linestyle="--", label="85% warning threshold")
    ax.set(title="Storage Capacity Forecast", xlabel="Date", ylabel="Storage utilisation (%)")
    ax.set_ylim(0, 100)
    ax.grid(alpha=0.25)
    ax.legend()
    fig.tight_layout()
    if output_file:
        fig.savefig(output_file, dpi=150, bbox_inches="tight")
    return fig


if __name__ == "__main__":
    from pathlib import Path
    Path("screenshots").mkdir(exist_ok=True)
    history = load_storage_history()
    _, prediction = forecast_storage(history)
    plot_forecast(history, prediction, "screenshots/capacity_forecast.png")
