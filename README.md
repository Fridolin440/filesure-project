# FileSure - Company Intelligence Dashboard

## Project Overview
A company intelligence dashboard that processes
corporate filing data and presents financial insights
using Python and Streamlit.

## Company
Tarangini Packaging Private Limited

## Features
- Financial performance dashboard
- Revenue and profit visualization
- Company filing timeline
- Duplicate record removal
- Date standardization
- Financial unit normalization
- Missing financial year detection
- Financial anomaly detection
- Data quality report

## Technologies Used
- Python
- Streamlit
- Pandas
- JSON
- Git and GitHub

## How to Run

Install the required libraries:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
streamlit run app.py
```

## Data Quality
Financial amounts are standardized into lakhs.
Suspicious financial values are flagged rather
than modified without verification.

## Limitations
Some data quality messages are currently hardcoded.
Anomaly detection uses a 50% revenue change threshold.
Further validation is required.

## Conclusion
This dashboard transforms raw corporate filing
data into understandable financial insights.