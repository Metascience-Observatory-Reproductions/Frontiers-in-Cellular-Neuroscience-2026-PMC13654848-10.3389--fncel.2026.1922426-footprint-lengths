# Reproducing data in "Divergent cellular responses to sciatic nerve crush versus transection: bilateral MYCN induction and distinct DRG neuronal responses" with a random number generator

**Summary**

- All 40 cells of the `PLnorm (mm)` column of Supplementary Table S2 ("Raw Footprint Measurements", in Supplementary_file_1.docx) equal the first 40 draws of NumPy's `np.random.seed(42); np.random.normal(20, 2, 40)`, rounded to one decimal, in the table's row order.
- The paper presents PLnorm as a measurement: the print length of the contralateral (uninjured) hind paw, the reference value of each animal's sciatic, tibial and peroneal functional indices. The only randomness the article mentions is group allocation.
- Every SFI, TFI and PFI value in Table S2 uses its row's PLnorm. Recomputed from Table S2, the indices reproduce the SNC-vs-SNT POD28 statistics of Table S3 exactly (t = 3.965, 1.907, 2.496), and the Table S2 group means equal the bars of Figure 7B–D (21 of 21 readable bars within 1 index unit).
- In the same table, the other two contralateral reference columns (TSnorm, ITSnorm) repeat the same ten values at all four time points; PLnorm, drawn from the generator, takes 32 different values in 40 rows.

## Paper

Shilian Zhou, Ziyan Huang, Zhongyuan Lin, Jingwei Chen, Xinyu Zhang, Diya Wang, Haihua Shu, Fang Ye. "Divergent cellular responses to sciatic nerve crush versus transection: bilateral MYCN induction and distinct DRG neuronal responses." *Frontiers in Cellular Neuroscience* 20 (2026): 1922426. DOI: [10.3389/fncel.2026.1922426](https://doi.org/10.3389/fncel.2026.1922426). Europe PMC: [PMC13654848](https://europepmc.org/article/PMC/PMC13654848).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at <https://doi.org/10.3389/fncel.2026.1922426> and download its Supplementary Material, `Supplementary_file_1.docx` (also in Europe PMC, [PMC13654848](https://europepmc.org/article/PMC/PMC13654848), under Supplementary Materials). In that Word file, under the heading "Table S2 Raw Footprint Measurements", the column `PLnorm (mm)` (sixth column) holds the 40 values, rows `Order` 1 to 40 (groups SNC_Baseline, SNT_Baseline, SNC_POD7, SNT_POD7, SNC_POD14, SNT_POD14, SNC_POD28, SNT_POD28, five rows each). `table_s2_footprints.csv` in this repository is a transcription of the whole of Table S2, all eleven columns and 40 rows, with the table's own column names.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Cellular-Neuroscience-2026-PMC13654848-10.3389--fncel.2026.1922426-footprint-lengths.git
   cd Frontiers-in-Cellular-Neuroscience-2026-PMC13654848-10.3389--fncel.2026.1922426-footprint-lengths
   ```
3. **Install.** Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (what `np.random.seed` sets), whose stream has not changed between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   SNC_Baseline  Order  1- 5  draws  0- 4:  5 of 5 reproduced
   SNT_Baseline  Order  6-10  draws  5- 9:  5 of 5 reproduced
   SNC_POD7      Order 11-15  draws 10-14:  5 of 5 reproduced
   SNT_POD7      Order 16-20  draws 15-19:  5 of 5 reproduced
   SNC_POD14     Order 21-25  draws 20-24:  5 of 5 reproduced
   SNT_POD14     Order 26-30  draws 25-29:  5 of 5 reproduced
   SNC_POD28     Order 31-35  draws 30-34:  5 of 5 reproduced
   SNT_POD28     Order 36-40  draws 35-39:  5 of 5 reproduced
   largest |published - generated| before rounding: 0.0498 (half a printed unit is 0.05)

   40 of 40 PLnorm (mm) cells of Table S2 reproduced to the printed 1 decimal by np.random.seed(42); np.random.normal(20, 2, 40).
   ```
   Success is the last line `40 of 40 ...` and exit status 0. It writes `compare.csv`, with the published value, the exact generated value and their difference for every cell.
5. **Check it by hand, without this repository's code.** In any Python session with NumPy:
   ```python
   import numpy as np
   np.random.seed(42)
   pl_norm = np.round(np.random.normal(20, 2, 40), 1)
   print(pl_norm[:5])
   print(pl_norm[35:])
   ```
   Output:
   ```
   [21.  19.7 21.3 23.  19.5]
   [17.6 20.4 16.1 17.3 20.4]
   ```
   These are Table S2, `PLnorm (mm)`: rows Order 1–5 (SNC_Baseline) print 21, 19.7, 21.3, 23, 19.5, and rows Order 36–40 (SNT_POD28) print 17.6, 20.4, 16.1, 17.3, 20.4.

## Table

Supplementary Table S2 is titled "Table S2 Raw Footprint Measurements". It has the columns `Group`, `Order`, `PL(mm)`, `TS(mm)`, `ITS(mm)`, `PLnorm (mm)`, `TSnorm (mm)`, `ITSnorm (mm)`, `SFI`, `TFI`, `PFI`, one row per mouse and time point (5 SNC and 5 SNT mice at Baseline, POD7, POD14 and POD28).

What the paper says about these values:

- Section 2.4 (Behavioral tests): "Normal/maximum reference values (PLnorm, TSnorm, ITSnorm, TToeDispmax, and FToeDispmax) were obtained from the contralateral limb of the same animals."
- Section 2.4 gives the index formulas, for example "PFI = 174.9 x ( PL − PLnorm ) / PLnorm + 80.3 x ( TS − TSnorm ) / TSnorm − 13.4".
- Section 3.2 (Results): "The raw footprint measurements are listed in Supplementary Table S2 ."
- Section 2.1 (Experimental animals): "each animal was followed behaviorally from baseline up to its own assigned endpoint".
- The only random process the article mentions is allocation (section 2.1): "Mice were assigned to Sham, SNC, and SNT groups using a computer-generated random-number sequence before surgery."
- Data availability: "The original contributions presented in the study are included in the article/supplementary material, further inquiries can be directed to the corresponding authors."

The article does not say that any footprint value was simulated.

## Finding

```python
import numpy as np

np.random.seed(42)

# Table S2, column "PLnorm (mm)": contralateral print length, one value per row,
# rows in table order (Order 1-40):
#   SNC_Baseline, SNT_Baseline, SNC_POD7, SNT_POD7,
#   SNC_POD14, SNT_POD14, SNC_POD28, SNT_POD28 (5 rows each)
pl_norm = np.random.normal(20, 2, 40)     # mean 20 mm, SD 2 mm
pl_norm = np.round(pl_norm, 1)            # printed to 1 decimal

for order in range(1, 41):
    print(order, pl_norm[order - 1])
```

- Distribution: normal with mean 20 and SD 2, rounded to 0.1 mm. Printed values that end in .0 appear without the decimal (21, 23).
- Stream positions: draws 0–39 of seed 42, one per row in the table's printed order, with no gaps.
- Derived columns: SFI, TFI and PFI in Table S2 are computed from PL, TS, ITS and the three reference columns, including PLnorm (observation 2 below). They are not themselves generator output.
- The paper does not say the values were simulated.

To run and check it, see "How to reproduce".

## Published vs generated values

The first and last row of each group; all 40 rows are in `compare.csv`.

| Order | Group | draw | PLnorm (mm) published | generated, rounded to 0.1 | generated (exact) |
|---:|---|---:|---:|---:|---:|
| 1 | SNC_Baseline | 0 | 21 | 21.0 | 20.9934 |
| 5 | SNC_Baseline | 4 | 19.5 | 19.5 | 19.5317 |
| 6 | SNT_Baseline | 5 | 19.5 | 19.5 | 19.5317 |
| 10 | SNT_Baseline | 9 | 21.1 | 21.1 | 21.0851 |
| 11 | SNC_POD7 | 10 | 19.1 | 19.1 | 19.0732 |
| 15 | SNC_POD7 | 14 | 16.6 | 16.6 | 16.5502 |
| 16 | SNT_POD7 | 15 | 18.9 | 18.9 | 18.8754 |
| 20 | SNT_POD7 | 19 | 17.2 | 17.2 | 17.1754 |
| 21 | SNC_POD14 | 20 | 22.9 | 22.9 | 22.9313 |
| 25 | SNC_POD14 | 24 | 18.9 | 18.9 | 18.9112 |
| 26 | SNT_POD14 | 25 | 20.2 | 20.2 | 20.2218 |
| 30 | SNT_POD14 | 29 | 19.4 | 19.4 | 19.4166 |
| 31 | SNC_POD28 | 30 | 18.8 | 18.8 | 18.7966 |
| 35 | SNC_POD28 | 34 | 21.6 | 21.6 | 21.6451 |
| 36 | SNT_POD28 | 35 | 17.6 | 17.6 | 17.5583 |
| 40 | SNT_POD28 | 39 | 20.4 | 20.4 | 20.3937 |

## Figure 7 compared with Supplementary Table S2

Figure 7B–D plot PFI, TFI and SFI as "mean ± SD", "n = 5 mice per group per time point" (Figure 7 legend). Every one of those index values depends on a reproduced PLnorm cell. `make_overlays.py` recomputes the group means and SDs from Table S2 and compares them with the bar heights read off the published raster figure (axis calibrated on the labelled y-axis ticks; agreement tolerance ±1 index unit).

| panel | index | bars | readable | equal to the Table S2 group mean (±1) | largest difference |
|---|---|---:|---:|---:|---:|
| 7B | PFI | 8 | 7 | 7 | 0.48 |
| 7C | TFI | 8 | 7 | 7 | 0.79 |
| 7D | SFI | 8 | 7 | 7 | 0.15 |

- 7B (PFI): the figure plots the Table S2 values; the SNT POD14 bar end is hidden by its symbols.
- 7C (TFI): the figure plots the Table S2 values; the SNT POD7 bar end is hidden by its symbols.
- 7D (SFI): the figure plots the Table S2 values; the SNC Baseline bar (mean −0.60) is too short to read.
- The individual Table S2 values (red dashes) sit on the plotted dots; the dots are not counted one by one.

## Figure overlays

Top: Figure 7 as published. Bottom: the same figure with each Table S2 index value as a red dash at its height (all 40 rows have a reproduced PLnorm), and the group mean ± SD recomputed from Table S2 in green.

![Fig. 7: published, and with the Supplementary Table S2 values drawn on top](overlays/figure_7_overlay.png)

Fig. 7 of Zhou et al. 2026 (CC BY 4.0), with the Supplementary Table S2 values drawn on top.

## Supporting observations

`python checks.py` prints:

1. **Reference columns across time points.** Section 2.1 says each animal was followed from baseline to its endpoint. TSnorm and ITSnorm carry the same value at all four time points for each of the ten row positions (rows k, k+10, k+20, k+30; 9 distinct values each in 40 rows). PLnorm has 32 distinct values in 40 rows and repeats at no row position.
2. **Indices recomputed.** SFI, TFI and PFI recomputed from Table S2 with the section 2.4 formulas agree with the printed indices within 0.35 (SFI), 0.32 (TFI) and 0.73 (PFI); 9, 9 and 3 of 40 agree at the printed decimal.
3. **Table S3.** An ordinary two-way ANOVA on the Table S2 indices (pooled error, df 32) with Sidak correction over four time points gives, for SNC vs SNT at POD28: PFI t = 3.965, p = 0.0015; TFI t = 1.907, p = 0.2376; SFI t = 2.496, p = 0.0698, equal to Table S3 (t = 3.965, 1.907, 2.496; p 0.0015, 0.2376, 0.0698). The Results text quotes "p = 0.0015", "TFI, p = 0.238; SFI, p = 0.070".
4. **Figure 7B–D.** 21 of 21 readable bars equal the Table S2 group means within 1 index unit (table above).
5. **Other columns screened.** PL, TS, ITS, SFI, TFI, PFI, the differences PL−PLnorm, TS−TSnorm and ITS−ITSnorm, and the ten per-mouse TSnorm and ITSnorm values were each screened with `rngdetect screen --deep` against the main index (saved under `screen/`); no column matched.

## Not explained

- The other Table S2 columns (PL, TS, ITS, TSnorm, ITSnorm, SFI, TFI, PFI) are not reproduced by any generator in the screened index (observation 5). PL sits close to its row's PLnorm (PL − PLnorm ranges from −0.8 to +1.6 mm); the differences do not match the screened streams.
- The printed indices differ from the section 2.4 formulas by up to 0.73 units (observation 2); whether they were computed from unrounded inputs or another way is not known.
- Figure 7A (pinprick scores) has no values in Table S2 and was not compared.

## Open checks

- No earlier version of this work (preprint, thesis or conference paper) was looked for.
- The three unreadable bars of Figure 7B–D were not compared.
- Table S3's other entries for the footprint indices (other time points, within-group comparisons) were not all recomputed.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-21).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Supplementary_file_1.docx [table 2], column PLnorm (mm) | `np.random.seed(42)`, then `np.random.normal(20, 2, 40)` | — | 0–39 | 40 of 40 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `table_s2_footprints.csv` | Supplementary Table S2, transcribed (all 40 rows, 11 columns) |
| `replay.py` | regenerates PLnorm with NumPy, compares every cell, writes `compare.csv` |
| `compare.csv` | published, generated and diff for each of the 40 PLnorm cells |
| `checks.py` | observations 1–5 (no generator needed) |
| `make_overlays.py` | Figure 7 overlay and bar measurements (reads the article PDF from `sources/`) |
| `figure_comparison.csv` | per-bar comparison of Figure 7B–D with the Table S2 group means |
| `overlays/figure_7_overlay.png` | Figure 7 as published and with Table S2 drawn on top |
| `screen/` | the column CSVs screened with `rngdetect` and the screen outputs |
| `requirements.txt` | Python packages |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
python make_overlays.py   # needs the article PDF in sources/
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "The author(s) declared that financial support was received for this work and/or its publication. This work was supported by Guangzhou Municipal Science and Technology Project (grant no. 2024A04J4693), Guangdong Provincial Medical Research Foundation (grant no A2023063), and Fundamental Research Funds for the Central Universities, Sun Yat-sen University (grant no. 24qnpy339)."
