"""Assets for the NeurIPS 2026 poster (poster_neurips.tex) that differ from the COLM ones: the forgetting plot
redrawn from the paper's Table 2 (data/forgetting.json), and a paper QR code pointing at arXiv.
Figures copied verbatim from the arXiv source (2611.12016) live next to these in poster/figures/neurips/.

usage (from repo root): uv run python poster/make_neurips_assets.py
"""
import json
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
import segno
from matplotlib.patches import Rectangle

matplotlib.use("Agg")
ROOT = Path(__file__).resolve().parent.parent
FIG = ROOT / "poster/figures/neurips"
C = {"off": "#ff751f", "ssd": "#3ccb81", "on": "#0cc0df"}    # the paper's plot colors
CARDINAL = "#8c1515"
PAPER = "https://arxiv.org/abs/2611.12016"


def forgetting():
    """In-domain SciQA vs mean change on 6 general benchmarks (Table 2), Qwen2.5-7B on SciKnowEval Chemistry."""
    rows = json.loads((ROOT / "data/forgetting.json").read_text())["rows"]
    plt.rcParams.update({"font.size": 15, "axes.labelweight": "bold", "axes.labelsize": 18})
    fig, ax = plt.subplots(figsize=(6.6, 3.9))
    for r in rows:
        ax.plot(r["sciqa"], r["delta"], "o", ms=12 if r["method"] == "SSD" else 10, color=C[r["kind"]], mec="white", mew=1.5,
                zorder=3)
    at = {r["method"]: (r["sciqa"], r["delta"]) for r in rows}
    off = ((at["SFT"][0] + at["FKL"][0]) / 2, (at["SFT"][1] + at["FKL"][1]) / 2)
    for text, xy, dx, dy, ha in (("Off-policy (SFT, FKL)", off, 0, 18, "center"), ("On-policy", at["SDFT"], -14, 0, "right"),
                                 ("SSD", at["SSD"], -14, -6, "right")):
        ax.annotate(text, xy, xytext=(dx, dy), textcoords="offset points", ha=ha, va="center", fontsize=14,
                    fontweight="bold")
    ax.axhline(0, color="#999", lw=1, ls="--")
    ax.text(76.4, -0.35, "base model", ha="right", va="top", color="#777", fontsize=13)
    ax.annotate("", xy=(75.6, -2.6), xytext=(74.6, -3.6), arrowprops=dict(arrowstyle="->", color="#555", lw=1.6))
    ax.text(75.5, -3.75, "better", ha="center", va="top", color="#555", fontsize=13)
    ax.set_xlim(62, 76.5); ax.set_ylim(-8, 0.5)
    ax.set_xlabel("In-domain SciQA (%)"); ax.set_ylabel("Δ general benchmarks")
    ax.grid(alpha=.3); ax.set_axisbelow(True)
    fig.tight_layout(); fig.savefig(FIG / "forgetting.pdf", transparent=True); plt.close(fig)


def qr():
    """Paper QR as plain vector paths on a white tile with a quiet zone (same style as make_assets.qr)."""
    m = [list(r) for r in segno.make(PAPER, error="m").matrix]
    n, q = len(m), 2
    fig = plt.figure(figsize=(4, 4), facecolor="white"); ax = fig.add_axes([0, 0, 1, 1]); ax.axis("off")
    ax.set_xlim(-q, n + q); ax.set_ylim(n + q, -q)
    for y, row in enumerate(m):
        for x, v in enumerate(row):
            if v: ax.add_patch(Rectangle((x, y), 1.02, 1.02, color=CARDINAL, lw=0))
    fig.savefig(FIG / "qr_paper_arxiv.pdf"); plt.close(fig)


if __name__ == "__main__":
    FIG.mkdir(parents=True, exist_ok=True)
    forgetting(); qr()
