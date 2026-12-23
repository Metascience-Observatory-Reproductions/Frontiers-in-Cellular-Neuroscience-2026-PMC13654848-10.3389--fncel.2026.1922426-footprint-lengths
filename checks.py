"""Consistency checks on Supplementary Table S2 that need no random-number generator.

1. Which reference columns repeat across time points.
2. SFI, TFI and PFI recomputed from the Table S2 columns with the Methods formulas.
3. The Table S3 statistics for PFI, TFI and SFI recomputed from the Table S2 indices.
4. Figure 7B-D compared with Table S2 (reads figure_comparison.csv, written by make_overlays.py).
"""

import csv
import json
from collections import Counter
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "table_s2_footprints.csv", encoding="utf-8")))
col = lambda c: np.array([float(r[c]) for r in rows])  # noqa: E731
PL, TS, ITS = col("PL(mm)"), col("TS(mm)"), col("ITS(mm)")
PLn, TSn, ITSn = col("PLnorm (mm)"), col("TSnorm (mm)"), col("ITSnorm (mm)")
groups = list(dict.fromkeys(r["Group"] for r in rows))

print("1. Reference columns across the four time points (rows k, k+10, k+20, k+30)")
for name, v in (("PLnorm (mm)", PLn), ("TSnorm (mm)", TSn), ("ITSnorm (mm)", ITSn)):
    blocks = v.reshape(4, 10)          # Baseline, POD7, POD14, POD28 x (5 SNC + 5 SNT)
    same = int(np.all(blocks == blocks[0], axis=0).sum())
    print(f"   {name:13s} {len(set(v.tolist())):2d} distinct values in 40 rows; "
          f"{same} of 10 row positions carry the same value at all four time points")
print(f"   TSnorm per position: {TSn[:10].tolist()}")
print(f"   ITSnorm per position: {ITSn[:10].tolist()}")
print("   PLnorm group means (mm): " + ", ".join(
    f"{g} {PLn[[i for i, r in enumerate(rows) if r['Group'] == g]].mean():.2f}" for g in groups))

print("\n2. SFI, TFI, PFI recomputed from the Table S2 columns (Methods formulas)")
plf, tsf, itf = (PL - PLn) / PLn, (TS - TSn) / TSn, (ITS - ITSn) / ITSn
calc = {
    "SFI": -38.3 * plf + 109.5 * tsf + 13.3 * itf - 8.8,
    "TFI": -37.2 * plf + 104.4 * tsf + 45.6 * itf - 8.8,
    "PFI": 174.9 * plf + 80.3 * tsf - 13.4,
}
for k, v in calc.items():
    d = col(k) - v
    print(f"   {k}: largest |table - recomputed| {np.abs(d).max():.2f}, mean {d.mean():+.2f}; "
          f"{int((np.abs(d) <= 0.05).sum())} of 40 equal at the printed 1 decimal; "
          f"{int((np.abs(d) <= 0.5).sum())} of 40 within 0.5")

print("\n3. Table S3, SNC vs SNT at POD28: ordinary two-way ANOVA on Table S2 (pooled error,")
print("   df = 40 - 8 = 32), t = difference of means / sqrt(MSE * 2/5), Sidak over 4 time points")
published = {"PFI": ("3.965", "0.0015"), "TFI": ("1.907", "0.2376"), "SFI": ("2.496", "0.0698")}
for k in ("PFI", "TFI", "SFI"):
    y = col(k).reshape(8, 5)           # rows of Table S2 in groups of 5: SNC_B, SNT_B, SNC_7, ...
    mse = ((y - y.mean(1, keepdims=True)) ** 2).sum() / 32
    t = (y[6].mean() - y[7].mean()) / np.sqrt(mse * 2 / 5)
    p = 2 * stats.t.sf(abs(t), 32)
    p_sidak = 1 - (1 - p) ** 4
    print(f"   {k}: t = {t:.3f}, Sidak p = {p_sidak:.4f}   (Table S3: t={published[k][0]}, df 32, "
          f"p {published[k][1]})")

print("\n4. Figure 7B-D against Table S2 (figure_comparison.csv; bars read off the published image)")
fc = HERE / "figure_comparison.csv"
if fc.exists():
    fr = list(csv.DictReader(open(fc, encoding="utf-8")))
    for panel in dict.fromkeys(r["panel"] for r in fr):
        sub = [r for r in fr if r["panel"] == panel]
        read = [r for r in sub if r["published_bar"]]
        agree = [r for r in read if r["agree_within_1"] == "yes"]
        dmax = max(abs(float(r["diff_bar_minus_mean"])) for r in read)
        notes = Counter(r["note"] for r in sub if r["note"])
        print(f"   Fig. {panel} ({sub[0]['index']}): {len(agree)} of {len(read)} readable bars equal the "
              f"Table S2 group mean within 1 index unit (largest difference {dmax:.2f}); "
              f"{len(sub) - len(read)} not readable ({', '.join(f'{n}: {c}' for c, n in notes.items()) or 'none'})")
else:
    print("   figure_comparison.csv not found; run make_overlays.py")

print("\n5. Other Table S2 columns screened with rngdetect (screen/*_out/*.json, --deep, main index)")
for f in sorted((HERE / "screen").glob("*_out/*.json")):

    d = json.load(open(f, encoding="utf-8"))
    cols = next(csv.reader(open(HERE / "screen" / f.parent.name.replace("_out", ".csv"), encoding="utf-8")))
    print(f"   {f.parent.name.replace('_out', '.csv'):22s} columns {cols}: {d['n_sequences']} sequences, "
          f"{len(d['hits'])} hits" + (f"; {d['error']}" if d.get("error") else "; completed"))
