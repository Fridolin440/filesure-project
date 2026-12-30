from main import financial_data, timeline
from math import isclose

assert len(timeline) == 18
print("PASS: Cleaned filing count")

assert len(financial_data) == 8
print("PASS: Financial year count")

assert "2020-21" not in financial_data
print("PASS: Missing financial year")

assert isclose(financial_data["2021-22"]["revenue"], 412.9)
assert isclose(financial_data["2021-22"]["profit"], 29.8)
print("PASS: Revised financial values")

assert isclose(financial_data["2024-25"]["revenue"], 1124.6)
assert isclose(financial_data["2024-25"]["profit"], 102.3)
print("PASS: Latest financial values")

print("All tests passed successfully!")