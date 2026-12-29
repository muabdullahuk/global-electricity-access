"""Unweighted country-level urban vs rural differences."""
import pandas as pd
import sys
import json


def compare(data, diagnostics=None):
    if data.duplicated(['Country','Year','Location']).any():
        raise ValueError('Ambiguous country-year-location keys')
    first, last = data.Year.min(), data.Year.max()
    if data.empty or data.Year.isna().any() or first == last:
        raise ValueError("Two distinct endpoint years required")
    valid = data.Access_pct.between(0,100)
    wide = data.loc[valid].pivot(index=['Country','Year'], columns='Location', values='Access_pct')
    if not {"URBAN", "RURAL"}.issubset(wide.columns):
        raise ValueError("Missing endpoint observations")
    gap = (wide.URBAN - wide.RURAL).unstack("Year")
    if first not in gap.columns or last not in gap.columns:
        raise ValueError("Missing endpoint observations")
    paired = gap[[first,last]].dropna()
    if first == last or paired.empty:
        raise ValueError('No matched endpoints')
    if diagnostics is not None:
        for year in gap.columns:
            values = gap.loc[paired.index, year].dropna()
            if len(values):
                diagnostics[str(year)] = dict(n=len(values), median=round(float(values.median()), 4))
    return dict(rows=len(data), missing=int(data.Access_pct.isna().sum()),
                outside=int((~valid & data.Access_pct.notna()).sum()),
                paired=len(paired), first=int(first), last=int(last),
                first_median_pp=round(float(paired[first].median()),3),
                last_median_pp=round(float(paired[last].median()),3),
                narrower=int((paired[last]<paired[first]).sum()))


if __name__ == '__main__':
    print(json.dumps(compare(pd.read_excel(sys.argv[1], sheet_name='Cleaned_Data')),indent=2))
