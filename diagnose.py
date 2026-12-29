"""Reproduce the supplementary aggregates for the reference dataset."""
import json
from pathlib import Path
import sys

import pandas as pd

details = {}
from study import compare

result = compare(pd.read_excel(sys.argv[1], sheet_name="Cleaned_Data"), details)

if result != json.loads(Path(__file__).with_name("results.json").read_text()):
    sys.exit("Reference metrics differ. Check source version and dependencies.")
print(json.dumps(details, indent=2))
