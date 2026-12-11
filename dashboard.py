
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Page settings
st.set_page_config(
    page_title="Website Uptime Monitor",
    page_icon="🌐",
    layout="wide"
)

# Dashboard title
st.title("🌐 Website Uptime and Performance Monitor")
st.write("Monitoring and performance analysis of 15 public websites.")

if st.button("🔄 Refresh Dashboard"):
    st.rerun()

# Read dataset from GitHub repository
DATA_FILE = Path(__file__).parent / "reports" / "website_monitoring_dataset.csv"

if not DATA_FILE.exists():
    st.error("Dataset not found. Please upload the CSV file inside the reports folder.")
    st.stop()

df = pd.read_csv(DATA_FILE)

if df.empty:
    st.warning("No monitoring data available yet.")
    st.stop()

# Prepare data
df["response_time_ms"] = pd.to_numeric(
    df["response_time_ms"], errors="coerce"
)

total_checks = len(df)
up_checks = (df["status"] == "UP").sum()
http_errors = (df["status"] == "HTTP_ERROR").sum()
down_checks = (df["status"] == "DOWN").sum()

uptime = (up_checks / total_checks) * 100
avg_response = df["response_time_ms"].mean()

# Latest website status
st.subheader("🌐 Latest Website Status")

df = df.sort_values("checked_at", ascending=False)

latest_status = (
    df.groupby("website_name")
    .first()
    .reset_index()
)

latest_status["Status Indicator"] = latest_status["status"].map({
    "UP": "🟢 UP",
    "HTTP_ERROR": "🟡 HTTP ERROR",
    "DOWN": "🔴 DOWN"
})

st.dataframe(
    latest_status[[
        "website_name",
        "url",
        "Status Indicator",
        "status_code",
        "response_time_ms",
        "checked_at"
    ]],
    width="stretch"
)

# Monitoring overview
st.subheader("Monitoring Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Checks", total_checks)
col2.metric("Successful Checks", up_checks)
col3.metric("HTTP Errors", http_errors)
col4.metric("UP Percentage", f"{uptime:.2f}%")

st.divider()

# Performance overview
st.subheader("Performance Overview")

col1, col2 = st.columns(2)

with col1:
    st.metric("Average Response Time", f"{avg_response:.2f} ms")

with col2:
    st.metric("Websites Monitored", df["website_name"].nunique())

# Website-wise analysis
summary = df.groupby("website_name").agg(
    Total_Checks=("id", "count"),
    UP=("status", lambda x: (x == "UP").sum()),
    HTTP_Errors=("status", lambda x: (x == "HTTP_ERROR").sum()),
    DOWN=("status", lambda x: (x == "DOWN").sum()),
    Average_Response_Time=("response_time_ms", "mean")
).reset_index()

summary["UP_Percentage"] = (
    summary["UP"] / summary["Total_Checks"] * 100
).round(2)

st.divider()

# Overall status distribution
st.subheader("📊 Overall Status Distribution")

status_counts = df["status"].value_counts()

fig, ax = plt.subplots(figsize=(7, 5))
ax.pie(
    status_counts.values,
    labels=status_counts.index,
    autopct="%1.1f%%",
    startangle=90
)
ax.set_title("Website Monitoring Status")
st.pyplot(fig)
plt.close(fig)

# Website performance charts
st.subheader("Website Performance Charts")

chart1, chart2 = st.columns(2)

with chart1:
    st.write("**Average Response Time by Website**")
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(summary["website_name"], summary["Average_Response_Time"])
    ax.set_ylabel("Response Time (ms)")
    ax.set_xlabel("Website")
    ax.tick_params(axis="x", rotation=75)
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

with chart2:
    st.write("**Website UP Percentage**")
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(summary["website_name"], summary["UP_Percentage"])
    ax.set_ylabel("UP Percentage (%)")
    ax.set_xlabel("Website")
    ax.set_ylim(0, 100)
    ax.tick_params(axis="x", rotation=75)
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

st.divider()

# Website summary
st.subheader("Website-wise Statistics")
st.dataframe(summary, width="stretch")

# Monitoring history
st.subheader("Monitoring History")

selected_website = st.selectbox(
    "Select a website",
    ["All Websites"] + sorted(df["website_name"].unique().tolist())
)

if selected_website == "All Websites":
    filtered_df = df
else:
    filtered_df = df[df["website_name"] == selected_website]

st.dataframe(filtered_df, width="stretch")

# Download dataset
csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Monitoring Dataset",
    data=csv,
    file_name="website_monitoring_dataset.csv",
    mime="text/csv"
)

# Download analysis report
analysis_csv = summary.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Website Analysis Report",
    data=analysis_csv,
    file_name="website_analysis_report.csv",
    mime="text/csv"
)

st.caption(
    "Website Uptime Monitoring Project | "
    "Data collected using Python and SQLite"
)
