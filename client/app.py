import streamlit as st
import requests
import pandas as pd
import plotly.express as px

st.title("Log Analyzer")

API_URL = "http://127.0.0.1:8000"

uploaded_file = st.file_uploader("Upload log file", type=["txt"])

if uploaded_file:
    if st.button("Analyze file"):
        with st.spinner("Sending file to backend"):
            files = {"file": (uploaded_file.name, uploaded_file, "text/plain")}

            response = requests.post(f"{API_URL}/upload", files=files)

            if response.status_code != 200:
                st.error("Backend error!")
            else:
                data = response.json()
                metrics = data["metrics"]
                ai_text = data["ai_analysis"]
                st.success("Analysis Complete")

                # KPI Top Section
                st.subheader("📌 Key Metrics Overview")
                col1, col2, col3, col4 = st.columns(4)
                col1.metric("Total Logs", metrics["totalLogs"])
                col2.metric("INFO Logs", metrics["infoCount"])
                col3.metric("WARN Logs", metrics["warnCount"])
                col4.metric("ERROR Logs", metrics["errorCount"])

                st.divider()

                # Pie chart Log Breakdown
                log_df = pd.DataFrame({
                    "type": ["INFO", "WARN", "ERROR"],
                    "count": [metrics["infoCount"], metrics["warnCount"], metrics["errorCount"]]
                })
                pie = px.pie(log_df, names="type", values="count", title="Log Breakdown")
                st.plotly_chart(pie, width='stretch')

                # Bar Chart - Endpoint Hits
                endpoint_df = pd.DataFrame({
                    "endpoint": list(metrics["endpointHits"].keys()),
                    "hits": list(metrics["endpointHits"].values())
                })
                bar = px.bar(endpoint_df, x="endpoint", y="hits", title="Endpoint Hit Count", text="hits")
                st.plotly_chart(bar, width='stretch')

                # Line chart - Hourly traffic
                hourly_df = pd.DataFrame({
                    "hour": list(metrics["hourlyTraffic"].keys()),
                    "count": list(metrics["hourlyTraffic"].values())
                })
                line = px.line(hourly_df, x="hour", y="count", markers=True, title="Hourly Traffic Trend")
                st.plotly_chart(line, width='stretch')

                st.divider()

                # AI markdown result

                st.subheader("Analysis Report")
                st.markdown(ai_text)




