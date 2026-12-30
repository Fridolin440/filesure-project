import streamlit as st

st.set_page_config(
    page_title="FileSure",
    layout="wide"
)

st.title("FileSure - Company Intelligence Dashboard")

st.subheader("Tarangini Packaging Private Limited")

st.write("Company Financials and Filing Timeline")
from main import financial_data

import pandas as pd

st.subheader("Financial Performance")

df = pd.DataFrame.from_dict(
    financial_data, orient="index"
)

df.index.name = "Financial Year"

st.write("All amounts in lakhs")
latest = df.sort_index().iloc[-1]

col1, col2, col3 = st.columns(3)

col1.metric("Latest Revenue", f"₹{latest['revenue']} L")

col2.metric("Latest Profit", f"₹{latest['profit']} L")

col3.metric("Financial Years", len(df))
st.dataframe(df)
st.subheader("Revenue Trend")

st.line_chart(df["revenue"])

st.subheader("Profit Trend")

st.bar_chart(df["profit"])
from main import timeline

st.subheader("Company Filing Timeline")

timeline_df = pd.DataFrame(timeline)

st.dataframe(timeline_df[["filed", "form"]])
st.subheader("Missing Financial Years")

expected_years = [
    f"{year}-{str(year + 1)[-2:]}"
    for year in range(2016, 2025)
]

missing_years = [
    year for year in expected_years
    if year not in financial_data
]

if missing_years:
    st.warning("Missing financial years: " + ", ".join(missing_years))
else:
    st.success("No missing financial years")
    st.subheader("Financial Anomaly Detection")

anomaly_found = False

for i in range(1, len(df)):
    previous = df["revenue"].iloc[i - 1]
    current = df["revenue"].iloc[i]

    if previous != 0:
        change = ((current - previous) / previous) * 100

        if abs(change) > 50:
            anomaly_found = True

            st.warning(
                f"{df.index[i]}: Revenue changed by "
                f"{change:.2f}% compared to "
                f"{df.index[i - 1]}"
            )

if not anomaly_found:
    st.success("No financial anomalies detected")
    st.sidebar.title("FileSure")

st.sidebar.subheader("Company Information")

st.sidebar.write("Tarangini Packaging Private Limited")

st.sidebar.divider()

st.sidebar.subheader("Dashboard Overview")

st.sidebar.write("Financial Performance")
st.sidebar.write("Revenue and Profit Trends")
st.sidebar.write("Company Filing Timeline")
st.sidebar.write("Missing Financial Years")
st.sidebar.write("Financial Anomalies")

st.sidebar.divider()

st.sidebar.info("All financial amounts are in lakhs.")

st.divider()

st.caption("FileSure | Company Intelligence Dashboard")
st.divider()

st.subheader("Data Quality Report")

st.success("Duplicate filing S1081 removed.")

st.success("Different date formats standardized.")

st.success("Financial values converted into lakhs.")

st.info("Revised accounts used for 2021-22.")

st.warning("Financial records missing for 2020-21.")

st.warning("Unusual revenue drop in 2023-24. Verification required.")

st.warning("Loan repayment date appears before loan registration.")

st.caption("Suspicious values are flagged, not modified.")
import json

st.subheader("Automatic Data Validation")

with open("filings.json", "r", encoding="utf-8") as file:
    raw_data = json.load(file)

records = raw_data["filings"]

st.metric("Original Filing Records", len(records))

st.metric("Available Financial Years", len(financial_data))

if len(timeline) < len(records):
    st.info(
        f"Records removed: {len(records) - len(timeline)}"
    )
else:
    st.info("No reduction in filing records.")