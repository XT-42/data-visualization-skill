"""C16 — Diverging bars + companion metric panel (Retail poster, panel 06).

Left panel: diverging horizontal bars around a zero axis (negative left,
positive right). Right panel: same categories as aligned horizontal bars on
a warm-gray track (companion metric, e.g. median household income).
Each category keeps its own color across both panels.

Data schema:
{
  "categories": [
    {"label": "Traditional apparel", "color": "#21BF61",
     "diverging_value": -3.3, "companion_value": 81.7}, ...
  ],
  "left_title": "Visits compared to previous year",
  "right_title": "Trade area median household income",
  "left_format": "{:+.1f}%",
  "right_format": "${:.1f}K"
}
None/NaN diverging values render no bar; companion NaN renders track only.
"""
from matplotlib.patches import Rectangle

from ._common import (load_data, resolve_theme, new_fig, clean_ax, num,
                      title_block)

CHART_ID = "c16_diverging_dual_panel"

_DEFAULT_COLORS = ["#21BF61", "#A97CDD", "#76B9F4", "#FFE68F", "#FFB66C"]


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, row_height=0.42, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_retail", **theme_overrides)
    cats = d["categories"]
    n = len(cats)
    if figsize is None:
        figsize = (11.5, 1.5 + row_height * n)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.03, 0.08, 0.94, 0.76])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.6, n - 0.1)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    lf = d.get("left_format", "{:+g}")
    rf = d.get("right_format", "{:g}")
    # zones
    lab_x = 0.0
    l_zero, l_half = 0.375, 0.135      # left panel zero & half-width
    r_x0, r_x1 = 0.60, 0.93            # right panel bar zone
    dvals = [num(c.get("diverging_value")) for c in cats]
    cvals = [num(c.get("companion_value")) for c in cats]
    dmax = max([abs(v) for v in dvals if v is not None] + [1])
    cmax = max([v for v in cvals if v is not None] + [1])
    dscale, cscale = l_half / dmax, (r_x1 - r_x0) / cmax
    bh = 0.26

    # headers
    ax.text(l_zero, n - 0.05, d.get("left_title", ""), ha="center",
            va="bottom", fontsize=th["font_note"], fontweight="bold",
            color=th["text_muted"])
    ax.text((r_x0 + r_x1) / 2, n - 0.05, d.get("right_title", ""),
            ha="center", va="bottom", fontsize=th["font_note"],
            fontweight="bold", color=th["text_muted"])
    # zero axis
    ax.plot([l_zero, l_zero], [-0.45, n - 0.35], color=th["gray_900"], lw=1.0)

    for i, c in enumerate(cats):
        y = n - 1 - i
        color = c.get("color") or _DEFAULT_COLORS[i % len(_DEFAULT_COLORS)]
        ax.text(lab_x, y, str(c.get("label", "")), va="center",
                fontsize=th["font_label"], color=th["text"])
        dv = dvals[i]
        if dv is not None:
            w = abs(dv) * dscale
            x = l_zero - w if dv < 0 else l_zero
            ax.add_patch(Rectangle((x, y - bh / 2), max(w, 0.003), bh,
                                   facecolor=color, edgecolor="none"))
            tx = l_zero - w - 0.008 if dv < 0 else l_zero + w + 0.008
            ax.text(tx, y, lf.format(dv), va="center",
                    ha="right" if dv < 0 else "left",
                    fontsize=th["font_tick"], fontweight="bold",
                    color=th["text"])
        cv = cvals[i]
        ax.add_patch(Rectangle((r_x0, y - bh / 2), r_x1 - r_x0, bh,
                               facecolor=th["warm_gray_2"], edgecolor="none"))
        if cv is not None:
            ax.add_patch(Rectangle((r_x0, y - bh / 2),
                                   max(cv * cscale, 0.003), bh,
                                   facecolor=color, edgecolor="none"))
            ax.text(r_x0 + cv * cscale + 0.008, y, rf.format(cv),
                    va="center", fontsize=th["font_tick"],
                    fontweight="bold", color=th["text"])
    if source:
        fig.text(0.03, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig