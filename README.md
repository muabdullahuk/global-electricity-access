# Urban and rural electricity access

How did the urban minus rural access gap change among areas reporting both measures in 2000 and 2023?

**185 areas** had valid values at both endpoints. The median signed gap fell from **3.6 percentage points to 0.0**. The signed gap decreased for 100 areas. A zero median can coexist with substantial disparities in individual areas.

## Coverage and method

The workbook contains 15,696 rows. 571 access values were missing and two exceeded 100%. Exclude invalid percentages rather than truncating them. Reject duplicate country, location and year combinations. Pivot the rural and urban series, then compare the same areas at both endpoints. Each area has equal weight. This is not a population estimate. The narrower field in [results](results.json) counts decreases in the signed difference, including cases where it crosses zero.

Input sheet Cleaned_Data requires Country, Year, Location (URBAN or RURAL) and Access_pct.

## Run locally

Use Python 3.12 in a fresh virtual environment from the repository root.

```bash
python -m pip install -r requirements.txt
python -m unittest -v
python study.py "/path/to/SDG 7.1.1.xlsx"
```

## Provenance and scope

AI-assisted analytical extension of the SDG 7.1.1 Power BI exercise. Source field in the recovered workbook identifies the World Bank. Results describe that snapshot. The workbook and Power BI report are excluded.
