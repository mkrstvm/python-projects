"""AI-powered infrastructure monitoring dashboard."""

from datetime import datetime

import streamlit as st

from anomaly_detector import detect_anomalies, load_telemetry, plot_anomalies
from forecasting_engine import forecast_storage, load_storage_history, plot_forecast


st.set_page_config(page_title="AIOps Infrastructure Monitor", page_icon="📡", layout="wide")

st.title("AI-Powered Infrastructure Monitoring")
st.caption(f"Live monitoring view • Updated {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

telemetry = detect_anomalies(load_telemetry())
storage_history = load_storage_history()
_, storage_forecast = forecast_storage(storage_history, 30)

latest = telemetry.iloc[-1]

cpu_col, memory_col, disk_col = st.columns(3)
cpu_col.metric("Current CPU", f"{latest['cpu']:.1f}%", f"{telemetry.iloc[-1]['cpu'] - telemetry.iloc[-2]['cpu']:+.1f}%")
memory_col.metric("Current Memory", f"{latest['memory']:.1f}%", f"{telemetry.iloc[-1]['memory'] - telemetry.iloc[-2]['memory']:+.1f}%")
disk_col.metric("Current Disk", f"{storage_history.iloc[-1]['storage_usage']:.1f}%", f"85% warning threshold")

st.divider()
left, right = st.columns(2)
with left:
    st.subheader("Infrastructure anomaly detection")
    st.pyplot(plot_anomalies(telemetry))
    anomaly_count = int(telemetry["anomaly"].sum())
    st.info(f"Isolation Forest detected {anomaly_count} anomalous observation(s) in the 180-day dataset.")

with right:
    st.subheader("30-day capacity forecast")
    st.pyplot(plot_forecast(storage_history, storage_forecast))

ending_usage = float(storage_forecast.iloc[-1]["forecast_usage"])
days_to_threshold = None
threshold_rows = storage_forecast[storage_forecast["forecast_usage"] >= 85]
if not threshold_rows.empty:
    days_to_threshold = int((threshold_rows.iloc[0]["timestamp"] - storage_history.iloc[-1]["timestamp"]).days)

st.subheader("AI operational recommendation")
if ending_usage >= 85:
    recommendation = (
        f"Storage is projected to reach or exceed 85% within 30 days "
        f"(projected {ending_usage:.1f}%). Initiate capacity planning and archive inactive data."
    )
elif days_to_threshold:
    recommendation = (
        f"Storage is forecast at {ending_usage:.1f}% at day 30. Plan expansion within {days_to_threshold} days."
    )
else:
    recommendation = (
        f"Storage remains below the 85% threshold across the forecast horizon "
        f"(projected {ending_usage:.1f}% on day 30). Continue normal monitoring."
    )

if int(telemetry.iloc[-1]["anomaly"]):
    recommendation += " Review the latest CPU/network anomaly and recent deployment or workload changes."

st.success(recommendation)

with st.expander("View latest infrastructure readings"):
    st.dataframe(telemetry.tail(10).round(2), use_container_width=True)
