"""C18 — Maturity distribution 100% stacked bars (AI in CPG & Retail, Ex 2).

Horizontal 100%-stacked bars, one per group, segments labeled with percentages.

Data schema:
{
  "groups": [
    {"name": "CPG", "segments": [
        {"label": "Behind", "value": 6, "color": "#06E1AC"},
        {"label": "Explorers", "value": 76, "color": "#1CA8AE"},
        {"label": "Scaling impact", "value": 18, "color": "#4A53BB"}]},
    ...
  ],
  "segment_colors": ["#06E1AC", "#1CA8AE", "#4A53BB"]   # fallback cycle
}
Values normalized to 100 per group; None/NaN -> 0.
"""
import textwrap
from chartlib.transforms import normalize_percent

from matplotlib.patches import Rectangle

from ._common import load_data, resolve_theme, new_fig, clean_ax, num, title_block

CHART_ID = "c18_maturity_stacked_bars"


def _tc(hexcolor):
    h = hexcolor.lstrip("#")
    return "white" if sum(int(h[i:i+2], 16) for i in (0, 2, 4)) / 3 < 150 else "#002C12"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, bar_height=0.5, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_cgf", **theme_overrides)
    groups = d["groups"]
    n = len(groups)
    cycle = d.get("segment_colors", [th["mint"], th["teal"], th["indigo"]])
    if figsize is None:
        figsize = (9.5, 1.6 + 1.0 * n)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.04, 0.10, 0.92, 0.74])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.6, n - 0.2)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    x0, x1 = 0.16, 0.98
    for i, g in enumerate(groups):
        y = n - 1 - i
        ax.text(0.0, y, g["name"], va="center", fontsize=th["font_label"] + 1,
                fontweight="bold", color=th["text"])
        segs = g["segments"]
        vals = normalize_percent([s.get("value") for s in segs])
        tot = 100
        cx = x0
        for si, (s, v) in enumerate(zip(segs, vals)):
            w = (x1 - x0) * v / tot
            col = s.get("color") or cycle[si % len(cycle)]
            ax.add_patch(Rectangle((cx, y - bar_height / 2), w, bar_height,
                                   facecolor=col, edgecolor=th["bg"], lw=1))
            pct = round(v / tot * 100)
            if w > 0.04:
                ax.text(cx + w / 2, y, f"{pct}%", ha="center", va="center",
                        fontsize=th["font_value"], fontweight="bold",
                        color=_tc(col))
            elif pct > 0:
                ax.text(cx + w / 2, y + bar_height / 2 + 0.06, f"{pct}%",
                        ha="center", va="bottom", fontsize=th["font_note"],
                        fontweight="bold", color=th["text"])
            cx += w
        # segment legend under first group only
        if i == n - 1:
            lx = x0
            for si, s in enumerate(segs):
                col = s.get("color") or cycle[si % len(cycle)]
                ax.add_patch(Rectangle((lx, y - 0.62), 0.018, 0.06,
                                       facecolor=col, edgecolor="none"))
                ax.text(lx + 0.024, y - 0.59, s["label"], va="center",
                        fontsize=th["font_note"], color=th["text"])
                lx += 0.024 + 0.011 * len(s["label"]) + 0.035
    if source:
        fig.text(0.04, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig
