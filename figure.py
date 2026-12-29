"""Render the published aggregates with Matplotlib 3.10.8."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
results = json.loads((root / "results.json").read_text())
plt.rcParams.update({
    "svg.fonttype": "none", "svg.hashsalt": "reference",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.spines.left": False, "axes.edgecolor": "#b5c4ce",
    "axes.labelcolor": "#233950", "text.color": "#162d45",
    "xtick.color": "#364f63", "ytick.color": "#364f63",
    "font.size": 11, "axes.titleweight": "bold",
})
teal, blue, grey = "#00766d", "#3357ac", "#617585"
details = json.loads((root / "diagnostics.json").read_text())

fig, ax = plt.subplots(figsize=(9, 4.6))
years = sorted(details)
ax.plot([int(y) for y in years], [details[y]["median"] for y in years],
        "o-", color=teal, lw=2, ms=5)
ax.axhline(0, lw=1, color=grey)
ax.set(ylabel="Median urban minus rural access (pp)", xlabel="Year")
ax.set_xticks([2000, 2005, 2010, 2015, 2020, 2023])

fig.suptitle("Electricity access across 185 matched areas", fontsize=16, fontweight="bold")
fig.tight_layout(pad=1.5)
fig.savefig(root / "figure.svg", metadata={"Date": None})
