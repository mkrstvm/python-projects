"""Infrastructure telemetry anomaly detection."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest


DATA_FILE = Path(__file__).with_name("infrastructure_telemetry.csv")


def generate_telemetry(days: int = 180, seed: int = 42) -> pd.DataFrame:
    """Generate realistic hourly-like telemetry and one obvious CPU spike."""
    rng = np.random.default_rng(seed)
    timestamps = pd.date_range("2026-01-01", periods=days, freq="D")
    cpu = np.clip(55 + 8 * np.sin(np.arange(days) / 7) + rng.normal(0, 3, days), 20, 95)
    memory = np.clip(62 + 0.04 * np.arange(days) + rng.normal(0, 2.5, days), 30, 95)
    network = np.clip(300 + 40 * np.cos(np.arange(days) / 5) + rng.normal(0, 25, days), 50, 600)

    # Synthetic anomalies: CPU spike and a later network spike.
    cpu[120] = 94
    network[155] = 580

    data = pd.DataFrame({
        "timestamp": timestamps,
        "cpu": cpu,
        "memory": memory,
        "network": network,
    })
    data.to_csv(DATA_FILE, index=False)
    return data


def load_telemetry() -> pd.DataFrame:
    if not DATA_FILE.exists():
        generate_telemetry()
    return pd.read_csv(DATA_FILE, parse_dates=["timestamp"])


def detect_anomalies(data: pd.DataFrame, contamination: float = 0.05) -> pd.DataFrame:
    features = data[["cpu", "memory", "network"]]
    model = IsolationForest(contamination=contamination, random_state=42)
    data = data.copy()
    data["anomaly"] = model.fit_predict(features)
    data["anomaly"] = data["anomaly"].map({1: 0, -1: 1})
    data["anomaly_score"] = -model.score_samples(features)
    return data


def plot_anomalies(data: pd.DataFrame, output_file: str | None = None) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(data["timestamp"], data["cpu"], label="CPU utilisation", color="#377DFF")
    anomalies = data[data["anomaly"] == 1]
    ax.scatter(anomalies["timestamp"], anomalies["cpu"], color="#E53935", s=60,
               zorder=3, label="Detected anomaly")
    ax.axhline(85, color="#F59E0B", linestyle="--", linewidth=1, label="85% stress level")
    ax.set(title="CPU Utilisation and Detected Anomalies", xlabel="Date", ylabel="CPU (%)")
    ax.grid(alpha=0.25)
    ax.legend()
    fig.tight_layout()
    if output_file:
        fig.savefig(output_file, dpi=150, bbox_inches="tight")
    return fig


if __name__ == "__main__":
    telemetry = detect_anomalies(load_telemetry())
    plot_anomalies(telemetry, "screenshots/anomaly_detection.png")
