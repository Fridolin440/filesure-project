import streamlit as st
import pandas as pd
import plotly.express as px
import json

st.set_page_config(
    page_title="FileSure | Company Intelligence",
    layout="wide"
)

from main import financial_data, timeline

# Website design
st.markdown("""
<style>
.stApp {
    background-color: #F8F9FA;
    color: #212529;
}
[data-testid="stSidebar"] {
    background-color: #E9ECEF;
}
[data-testid="stSidebar"] * {
    color: #212529;
}
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #DEE2E6;
    padding: 20px;
    border-radius: 8px;
}
[data-testid="stMetric"] * {
    color: #212529;
}
h1, h2, h3, p, label {
    color: #212529;
}
</style>
""", unsafe_allow_html=True)

# Prepare financial data
df = pd.DataFrame.from_dict(
    financial_data,
    orient="index"
).sort_index()

df.index.name = "Financial Year"
df = df.reset_index()

timeline_df = pd.DataFrame(timeline)

# Chart appearance
def show_chart(fig):
    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#212529"),
        height=350,
        margin=dict(l=30, r=30, t=55, b=30)
    )

    fig.update_xaxes(gridcolor="#E9ECEF")
    fig.update_yaxes(gridcolor="#E9ECEF")
    fig.update_xaxes(
        tickangle=0,
        tickfont=dict(size=10),
        title_text="",
        automargin=True,
        labelalias={
            "2016-17": "16/17",
            "2017-18": "17/18",
            "2018-19": "18/19",
            "2019-20": "19/20",
            "2021-22": "21/22",
            "2022-23": "22/23",
            "2023-24": "23/24",
            "2024-25": "24/25"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        theme=None
    )

# Sidebar
st.sidebar.title("FileSure")
st.sidebar.caption("Company Intelligence Platform")
st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Financial Records",
        "Filing Timeline",
        "Data Quality"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Financial amounts in INR lakhs")

# Main heading
st.title("Company Intelligence Dashboard")
st.subheader("Tarangini Packaging Private Limited")
st.divider()

# Overview page
if page == "Overview":

    latest = df.iloc[-1]

    margin = (
        latest["profit"] / latest["revenue"] * 100
        if latest["revenue"] != 0 else 0
    )

    st.caption(
        f"Latest Financial Year: {latest['Financial Year']}"
    )

    c1, c2, c3, c4 = st.columns([1.4, 1.2, 1, 1])

    c1.metric(
        "Latest Revenue",
        f"₹{latest['revenue']:,.1f}"
    )

    c2.metric(
        "Latest Profit",
        f"₹{latest['profit']:,.1f}"
    )

    c3.metric(
        "Profit Margin",
        f"{margin:.2f}%"
    )

    c4.metric(
        "Total Filings",
        len(timeline)
    )

    st.divider()

    years = st.multiselect(
        "Select Financial Years",
        df["Financial Year"].tolist(),
        default=df["Financial Year"].tolist()
    )

    filtered = df[
        df["Financial Year"].isin(years)
    ]

    # First row of charts
    left, right = st.columns(2)

    with left:

        fig = px.line(
            filtered,
            x="Financial Year",
            y="revenue",
            markers=True,
            title="Revenue Trend",
            labels={"revenue": "Revenue (₹ Lakhs)"}
        )

        fig.update_traces(
            line=dict(color="#495057", width=3),
            marker=dict(color="#343A40", size=7)
        )

        show_chart(fig)

    with right:

        profit_df = filtered.copy()

        profit_df["Status"] = profit_df["profit"].apply(
            lambda x: "Profit" if x >= 0 else "Loss"
        )

        fig = px.bar(
            profit_df,
            x="Financial Year",
            y="profit",
            color="Status",
            color_discrete_map={
                "Profit": "#ADB5BD",
                "Loss": "#343A40"
            },
            title="Profit and Loss",
            labels={"profit": "Profit (₹ Lakhs)"}
        )

        fig.update_xaxes(
            categoryorder="category ascending"
        )

        show_chart(fig)

    # Second row of charts
    left, right = st.columns(2)

    with left:

        counts = (
            timeline_df["form"]
            .value_counts()
            .rename_axis("Form")
            .reset_index(name="Count")
        )

        fig = px.pie(
            counts,
            names="Form",
            values="Count",
            hole=0.60,
            title="Filing Distribution",
            color_discrete_sequence=[
                "#212529",
                "#495057",
                "#6C757D",
                "#868E96",
                "#ADB5BD",
                "#CED4DA",
                "#DEE2E6",
                "#E9ECEF"
            ]
        )

        fig.update_traces(
            textposition="outside",
            marker=dict(
                line=dict(color="#FFFFFF", width=2)
            )
        )

        show_chart(fig)

    with right:

        fig = px.bar(
            filtered,
            x="revenue",
            y="Financial Year",
            orientation="h",
            title="Annual Revenue Comparison",
            labels={"revenue": "Revenue (₹ Lakhs)"}
        )

        fig.update_traces(
            marker_color="#ADB5BD"
        )

        show_chart(fig)

# Financial records page
elif page == "Financial Records":

    st.subheader("Financial Records")

    st.dataframe(
        df,
        use_container_width=True
    )

    st.download_button(
        "Download Financial Records",
        df.to_csv(index=False),
        "financial_records.csv",
        "text/csv"
    )

# Filing timeline page
elif page == "Filing Timeline":

    st.subheader("Company Filing Timeline")

    st.dataframe(
        timeline_df[["filed", "form"]],
        use_container_width=True
    )

# Data quality page
elif page == "Data Quality":

    st.subheader("Data Quality Report")

    with open("filings.json", encoding="utf-8") as file:
        raw_data = json.load(file)

    original = len(raw_data["filings"])

    c1, c2, c3 = st.columns(3)

    c1.metric("Original Records", original)
    c2.metric("Cleaned Records", len(timeline))
    c3.metric(
        "Records Removed",
        original - len(timeline)
    )

    expected_years = [
        f"{year}-{str(year + 1)[-2:]}"
        for year in range(2016, 2025)
    ]

    missing = [
        year for year in expected_years
        if year not in financial_data
    ]

    st.subheader("Missing Financial Years")

    if missing:
        st.write(", ".join(missing))
    else:
        st.write("No missing financial years.")

    st.subheader("Financial Anomalies")

    anomalies = []

    for i in range(1, len(df)):

        previous = df.iloc[i - 1]
        current = df.iloc[i]

        if previous["revenue"] != 0:

            change = (
                (current["revenue"] - previous["revenue"])
                / previous["revenue"] * 100
            )

            if abs(change) > 50:

                anomalies.append({
                    "Financial Year": current["Financial Year"],
                    "Compared With": previous["Financial Year"],
                    "Revenue Change": f"{change:.2f}%"
                })

    if anomalies:
        st.dataframe(
            pd.DataFrame(anomalies),
            use_container_width=True
        )
    else:
        st.write("No financial anomalies detected.")

    st.caption(
        "Unusual financial values are flagged for verification, not modified."
    )

st.divider()
st.caption("FileSure | Company Intelligence Platform")