"""Regenerate the PLnorm (mm) column of Supplementary Table S2 ("Raw Footprint Measurements")
with NumPy's legacy generator, and compare every cell with the published table.

Recipe: np.random.seed(42); np.random.normal(20, 2, 40), rounded to 1 decimal, in the table's
row order (Order 1-40). Writes compare.csv and exits non-zero if any cell differs.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

rows = list(csv.DictReader(open(HERE / "table_s2_footprints.csv", encoding="utf-8")))

rs = np.random.RandomState(42)          # = np.random.seed(42)
z = rs.standard_normal(len(rows))       # np.random.normal(20, 2, n) = 20 + 2 * z
generated = 20 + 2 * z

out, ok, largest = [], 0, 0.0
for i, r in enumerate(rows):
    pub_text = r["PLnorm (mm)"]
    pub = float(pub_text)
    gen = float(generated[i])
    d = pub - gen
    largest = max(largest, abs(d))
    # printed to 1 decimal ("21" is 21.0 with the trailing zero dropped)
    if round(gen, 1) == pub:
        ok += 1
    out.append({"Order": r["Order"], "Group": r["Group"], "draw": i,
                "PLnorm_published": pub_text, "PLnorm_generated": repr(gen),
                "PLnorm_diff": "0" if d == 0 else f"{d:.2e}"})

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for grp in dict.fromkeys(r["Group"] for r in rows):
    idx = [i for i, r in enumerate(rows) if r["Group"] == grp]
    n_ok = sum(round(float(generated[i]), 1) == float(rows[i]["PLnorm (mm)"]) for i in idx)
    print(f"{grp:13s} Order {rows[idx[0]]['Order']:>2}-{rows[idx[-1]]['Order']:>2}  "
          f"draws {idx[0]:>2}-{idx[-1]:>2}:  {n_ok} of {len(idx)} reproduced")
print(f"largest |published - generated| before rounding: {largest:.4f} (half a printed unit is 0.05)")
print(f"\n{ok} of {len(rows)} PLnorm (mm) cells of Table S2 reproduced to the printed 1 decimal "
      f"by np.random.seed(42); np.random.normal(20, 2, 40).")
sys.exit(0 if ok == len(rows) else 1)
