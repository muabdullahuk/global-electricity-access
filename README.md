# Urban and rural electricity access

![Electricity access across 185 matched areas](figure.svg)

How did the urban minus rural access gap change among areas reporting both measures in 2000 and 2023?

**185 areas** had valid values at both endpoints. The median signed gap fell from **3.6 percentage points to 0.0**. The signed gap decreased for 100 areas. A zero median can coexist with substantial disparities in individual areas.

## Does a smaller signed gap mean closer access rates?

A change from +2 to −5 percentage points reduces the signed difference but increases the distance between the two rates. Taking absolute values first gives a median distance of 3.9 percentage points in 2000 and 0.0 in 2023. On the same 185 matched areas, **110** moved closer to parity.

After loading the source sheet as `df`, reproduce the comparison with pandas.

```python
valid = df.loc[df.Access_pct.between(0, 100)]
rates = valid.pivot(index=["Country", "Year"], columns="Location", values="Access_pct")
distance = (rates.URBAN - rates.RURAL).abs().unstack("Year")[[2000, 2023]].dropna()
print(distance.median().round(1))
print((distance[2023] < distance[2000]).sum())
```

## Coverage and method

The workbook contains 15,696 rows. 571 access values were missing and two exceeded 100%. Exclude invalid percentages rather than truncating them. Reject duplicate country, location and year combinations. Pivot the rural and urban series, then compare the same areas at both endpoints. Each area has equal weight. This is not a population estimate. The narrower field in [results](results.json) counts decreases in the signed difference, including cases where it crosses zero.

Input sheet Cleaned_Data requires Country, Year, Location (URBAN or RURAL) and Access_pct.

## Coverage through time

Each year uses the endpoint cohort, retaining only areas with both measures in that year. Annual coverage ranges from 180 to 185 areas. A shift in the median can therefore reflect missing observations. The [annual series](diagnostics.json) includes each denominator. A negative gap means reported rural access is higher.

The chart can be regenerated without private records. Install the optional plotting dependency with `python -m pip install matplotlib==3.10.8` and run `python figure.py` from the repository root.

With the original input, replace `study.py` in the run command below with `diagnose.py` to reproduce [the supplementary results](diagnostics.json). The script checks the main metrics before printing the aggregates.

## Run locally

Use Python 3.12 in a fresh virtual environment from the repository root.

```bash
python -m pip install -r requirements.txt
python -m unittest -v
python study.py "/path/to/SDG 7.1.1.xlsx"
```

## Provenance and scope

Analytical extension of the SDG 7.1.1 Power BI exercise. Source field in the recovered workbook identifies the World Bank. Results describe that snapshot. The workbook and Power BI report are excluded.
