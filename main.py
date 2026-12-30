import json
from datetime import datetime
import streamlit as st

try:
    with open("filings.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, dict):
        raise ValueError("Invalid JSON structure.")

    if not isinstance(data.get("filings"), list):
        raise ValueError("Invalid filings data.")

    if not data["filings"]:
        raise ValueError("No filing records available.")

    if not data.get("company"):
        raise ValueError("Company name is missing.")

except (OSError, ValueError) as error:
    st.error(f"Unable to load data: {error}")
    st.stop()

filings = data["filings"]
cleaned_filings = []
seen_ids = set()

for filing in filings:
    if filing["id"] in seen_ids:
        print("Duplicate removed:", filing["id"])
        continue

    seen_ids.add(filing["id"])

    if "/" in filing["filed"]:
        filing["filed"] = datetime.strptime(
            filing["filed"], "%d/%m/%Y"
        ).strftime("%Y-%m-%d")

    cleaned_filings.append(filing)

print("Company:", data["company"])
print("Original records:", len(filings))
print("\nFINANCIAL RECORDS")

for filing in cleaned_filings:
    if "revenue" in filing or "profit" in filing:
        print(filing)
print("\nFINANCIAL UNITS")

for filing in cleaned_filings:
    if "revenue" in filing:
        print(
            filing["financial_year"],
            filing.get("unit"),
            filing["revenue"],
            filing.get("profit")
        )
financial_data = {}

for filing in cleaned_filings:
    if "revenue" not in filing:
        continue

    year = filing["financial_year"]
    unit = filing["unit"]
    revenue = filing["revenue"]
    profit = filing["profit"]

    if unit == "rupees":
        revenue = revenue / 100000
        profit = profit / 100000

    elif unit == "crores":
        revenue = revenue * 100
        profit = profit * 100

    financial_data[year] = {
        "revenue": round(revenue, 2),
        "profit": round(profit, 2)
    }

print("\nNORMALIZED FINANCIAL DATA")

for year, values in sorted(financial_data.items()):
    print(year, values)
timeline = sorted(
    cleaned_filings,
    key=lambda filing: filing["filed"]
)

print("\nCOMPANY TIMELINE")

for filing in timeline:
    print(filing["filed"], "-", filing["form"])
print("Cleaned records:", len(cleaned_filings))
