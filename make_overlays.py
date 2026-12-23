"""Draw the Table S2 functional indices (PFI, TFI, SFI) on Figure 7B-D of the article, and
measure the published bar heights.

Reads the Figure 7 raster image embedded in sources/10.3389--fncel.2026.1922426.pdf (page 7),
table_s2_footprints.csv and compare.csv. Writes overlays/figure_7_overlay.png (top: Figure 7
as published; bottom: the same with the file's values on top) and figure_comparison.csv.

Every index in Table S2 is computed with that row's PLnorm, the column replay.py reproduces, so
all index values are drawn in red (rows whose PLnorm cell is reproduced) - which is all 40 rows.

Axis calibration: the pixel rows of the labelled y-axis ticks, read off the embedded image
(3094 x 1993 px) and written below as constants. Bar positions: the centres of the bar outlines.
Nothing is fitted to the data.
"""

import csv
from pathlib import Path

import fitz  # PyMuPDF
import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
PDF = HERE / "sources" / "10.3389--fncel.2026.1922426.pdf"

# y-axis calibration per panel: (pixel row, label) of the top and bottom labelled ticks
# (centre of the tick mark), measured on the embedded image.
PANELS = {
    "PFI": dict(panel="7B", ticks=((248.0, 20.0), (853.0, -80.0)), snc_x=1895.5, snt_x=1984.0),
    "TFI": dict(panel="7C", ticks=((1290.5, 30.0), (1895.5, -120.0)), snc_x=306.0, snt_x=394.5),
    "SFI": dict(panel="7D", ticks=((1291.5, 20.0), (1895.5, -100.0)), snc_x=1923.0, snt_x=2010.0),
}
GROUP_STEP = 234.5    # px between the bars of consecutive time points (bar-outline centres)
BAR_HALF = 29         # px, half the outer width of a bar outline
TIMES = ["Baseline", "POD7", "POD14", "POD28"]
TOL = 1.0             # index units: agreement tolerance for bar heights


def y_of(v, ticks):
    (ya, va), (yb, vb) = ticks
    return ya + (v - va) * (yb - ya) / (vb - va)


def v_of(y, ticks):
    (ya, va), (yb, vb) = ticks
    return va + (y - ya) * (vb - va) / (yb - ya)


def figure_image():
    doc = fitz.open(PDF)
    page = doc[6]
    xref = page.get_images(full=True)[0][0]
    pix = fitz.Pixmap(doc, xref)
    img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)[..., :3]
    return img.copy()


def bar_end(img, x, ticks, colour):
    """Pixel row of the outer edge of a downward bar: follow both side lines of the bar outline
    down from the zero line. Returns None when the bar is too short to have side lines."""
    r, g, b = (img[..., i].astype(int) for i in range(3))
    mask = ((b > 100) & (r < 60) & (b - r > 60)) if colour == "blue" else ((r > 100) & (g < 50) & (b < 50))
    c = int(round(x))
    both = mask[:, c - BAR_HALF:c - BAR_HALF + 8].any(1) & mask[:, c + BAR_HALF - 8:c + BAR_HALF].any(1)
    y = int(round(y_of(0.0, ticks))) + 6
    if not both[y]:
        return None
    while both[y + 1]:
        y += 1
    # a clean bar end is an outline about 8 px thick across the bar's width; if the bar's whole
    # inner width is coloured for much longer than that, plotted symbols overlap the bar end and
    # the end cannot be read
    inner = mask[:, c - BAR_HALF + 10:c + BAR_HALF - 10].all(1)
    k = y
    while inner[k]:
        k -= 1
    if y - k > 12:
        return "overlap"
    return y + 0.5       # outer edge of the last outline row


def main():
    rows = list(csv.DictReader(open(HERE / "table_s2_footprints.csv", encoding="utf-8")))
    cmp_rows = {r["Order"]: r for r in csv.DictReader(open(HERE / "compare.csv", encoding="utf-8"))}
    img = figure_image()
    out = []
    fig, axes = plt.subplots(2, 1, figsize=(12, 2 * 12 * img.shape[0] / img.shape[1] + 0.8))
    for ax in axes:
        ax.imshow(img)
        ax.set_axis_off()
    ax = axes[1]
    n_agree = n_bars = 0
    for index, p in PANELS.items():
        t = p["ticks"]
        for gi, tp in enumerate(TIMES):
            for grp, x0, col in (("SNC", p["snc_x"], "blue"), ("SNT", p["snt_x"], "red")):
                x = x0 + GROUP_STEP * gi
                sel = [r for r in rows if r["Group"] == f"{grp}_{tp}"]
                vals = np.array([float(r[index]) for r in sel])
                reproduced = [round(float(cmp_rows[r["Order"]]["PLnorm_generated"]), 1)
                              == float(r["PLnorm (mm)"]) for r in sel]
                mean, sd = vals.mean(), vals.std(ddof=1)
                for v, ok in zip(vals, reproduced):
                    ax.plot([x - 26, x + 26], [y_of(v, t)] * 2, color="#ff2020" if ok else "#2060ff", lw=1.2)
                ax.plot([x], [y_of(mean, t)], marker="o", ms=5, mfc="none", mec="#00c000", mew=1.2)
                ax.plot([x, x], [y_of(mean - sd, t), y_of(mean + sd, t)], color="#00c000", lw=0.9)
                for v in (mean - sd, mean + sd):
                    ax.plot([x - 12, x + 12], [y_of(v, t)] * 2, color="#00c000", lw=0.9)
                ye = bar_end(img, x, t, col)
                pub = None if ye in (None, "overlap") else v_of(ye, t)
                note = {None: "bar too short to read", "overlap": "symbols overlap the bar end"}.get(ye, "") \
                    if not isinstance(ye, float) else ""
                agree = pub is not None and abs(pub - mean) <= TOL
                if pub is not None:
                    n_bars += 1
                    n_agree += agree
                out.append({"panel": p["panel"], "index": index, "group": grp, "time": tp, "n": len(vals),
                            "file_mean": f"{mean:.2f}", "file_sd": f"{sd:.2f}",
                            "published_bar": "" if pub is None else f"{pub:.2f}",
                            "diff_bar_minus_mean": "" if pub is None else f"{pub - mean:.2f}",
                            "agree_within_1": "" if pub is None else ("yes" if agree else "no"), "note": note})
    ax.plot([], [], color="#ff2020", lw=1.5, label="Table S2 value (row's PLnorm reproduced)")
    ax.plot([], [], color="#00c000", marker="o", mfc="none", lw=0.9,
            label="mean ± SD recomputed from Table S2")
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.08), ncol=2, fontsize=9, frameon=False)
    axes[0].set_title("Figure 7 as published", fontsize=11)
    ax.set_title(f"Fig. 7B-D with Table S2 drawn on top: {n_agree} of {n_bars} readable bars (of 24) equal the Table S2 group mean "
                 f"(±{TOL:g} index unit)", fontsize=11)
    plt.tight_layout()
    (HERE / "overlays").mkdir(exist_ok=True)
    fig.savefig(HERE / "overlays" / "figure_7_overlay.png", dpi=170)
    with open(HERE / "figure_comparison.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(out[0]))
        w.writeheader()
        w.writerows(out)
    print(f"{n_agree} of {n_bars} measured bars within ±{TOL:g} of the Table S2 group mean; "
          f"wrote overlays/figure_7_overlay.png and figure_comparison.csv")


if __name__ == "__main__":
    main()
