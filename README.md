A company intelligence dashboard that processes
corporate filing data and presents financial insights
using Python and Streamlit.
Tarangini Packaging Private Limited
- Financial performance dashboard
- Revenue and profit visualization
- Company filing timeline
- Duplicate record removal
- Date standardization
- Financial unit normalization
- Missing financial year detection
- Financial anomaly detection
- Data quality report
- Python
- Streamlit
- Pandas
- JSON
- Git and GitHub
Install the required libraries:
```bash
pip install -r requirements.txt
```
Start the application:
```bash
streamlit run app.py
```
Financial amounts are standardized into lakhs.
Suspicious financial values are flagged rather
than modified without verification
Some data quality messages are currently hardcoded.
Anomaly detection uses a 50% revenue change threshold.
Further validation is required.
This dashboard transforms raw corporate filing
data into understandable financial insights.