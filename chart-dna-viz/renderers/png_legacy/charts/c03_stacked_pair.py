"""C03 — Paired 100% stacked columns with cross-year connectors (Exhibit 3, p7).

Each panel: two stacked columns (e.g. 2025 / 2030), same-source segments
linked by dashed lines; largest segment highlighted bright green, others
use the BCG gray ramp (dark at top).

Data schema:
{
  "panels": [
    {"title": "Hong Kong",
     "years": ["2025", "2030"],
     "totals": [2.9, 4.6],                 # optional, printed above columns
     "segments": [                          # bottom -> top order
        {"label": "Mainland China", "values": [59, 68]}, ...
     ],
     "highlight": "max"                     # or integer index, or null
    }, ...
  ],
  "unit_header": "CROSS-BORDER WEALTH BY SOURCE MARKET (IN $TRILLIONS)"
}
Values are normalized to 100% per column; None/NaN treated as 0.
"""
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

from ._common import (load_data, resolve_theme, new_fig, clean_ax, num,
                      title_block)

CHART_ID = "c03_stacked_pair"


def _seg_colors(segments, highlight, th):
    n = len(segments)
    if highlight == "max":
        hi = max(range(n), key=lambda i: num(segments[i]["values"][0], 0))
    elif isinstance(highlight, int):
        hi = highlight
    else:
        hi = None
    ramp = th["gray_ramp"][::-1]  # light -> dark going up
    colors, ri = [], 0
    for i in range(n):
        if i == hi:
            colors.append(th["green_bright"])
        else:
            colors.append(ramp[min(ri, len(ramp) - 1)])
            ri += 1
    return colors, hi


def _text_color(hexcolor):
    hexcolor = hexcolor.lstrip("#")
    r, g, b = (int(hexcolor[i:i + 2], 16) for i in (0, 2, 4))
    return "white" if (r + g + b) / 3 < 140 else "#1A1A1A"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           col_width=0.55, source=None, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme, **theme_overrides)
    panels = d["panels"]
    np_ = len(panels)
    if figsize is None:
        figsize = (6.2 * np_, 5.4)
    fig = new_fig(*figsize, theme=th)
    if title or subtitle:
        title_block(fig, title, subtitle, th)
    if d.get("unit_header"):
        fig.text(0.055, 0.90, d["unit_header"], fontsize=th["font_note"],
                 color=th["text_muted"], fontweight="bold")

    for pi, p in enumerate(panels):
        ax = fig.add_axes([0.05 + pi * (0.92 / np_), 0.08,
                           0.92 / np_ - 0.04, 0.76])
        clean_ax(ax)
        segs = p["segments"]
        years = p.get("years", ["A", "B"])
        colors, hi = _seg_colors(segs, p.get("highlight", "max"), th)
        xs = [0.0, 1.0]
        ax.set_xlim(-0.55, 2.75)
        ax.set_ylim(-8, 112)

        cum_tops = []   # per column: cumulative boundary list
        for ci, x in enumerate(xs):
            vals = [max(num(s["values"][ci], 0), 0) for s in segs]
            tot = sum(vals) or 1
            vals = [v / tot * 100 for v in vals]
            cum, tops = 0.0, []
            for si, v in enumerate(vals):
                ax.add_patch(Rectangle((x - col_width / 2, cum), col_width, v,
                                       facecolor=colors[si], edgecolor=th["bg"],
                                       linewidth=0.6))
                if v >= 5:
                    ax.text(x, cum + v / 2, f"{round(v)}%", ha="center",
                            va="center", fontsize=th["font_tick"],
                            color=_text_color(colors[si]), fontweight="bold")
                elif v > 0.5:
                    side = -1 if ci == 0 else 1
                    lx = x + side * (col_width / 2 + 0.06)
                    ax.text(lx + side * 0.04, cum + v / 2, f"{round(v)}%",
                            ha="left" if side > 0 else "right", va="center",
                            fontsize=th["font_note"], color=th["text_muted"])
                cum += v
                tops.append(cum)
            cum_tops.append(tops)
            # totals + year labels
            totals = p.get("totals")
            if totals and ci < len(totals) and num(totals[ci]) is not None:
                ax.text(x, 103, f"{num(totals[ci]):g}", ha="center",
                        fontsize=th["font_subtitle"] + 1, fontweight="bold",
                        color=th["text"])
            ax.text(x, -4, str(years[ci]), ha="center", va="top",
                    fontsize=th["font_label"], color=th["text"])

        # dashed connectors between same-segment boundaries
        for si in range(len(segs)):
            y0, y1 = cum_tops[0][si], cum_tops[1][si]
            ax.plot([xs[0] + col_width / 2, xs[1] - col_width / 2], [y0, y1],
                    linestyle=th["connector_style"],
                    color=th["connector_color"], lw=th["connector_width"])

        # legend right, top->bottom order
        ly = 98
        for si in range(len(segs) - 1, -1, -1):
            ax.add_patch(Rectangle((1.75, ly - 1.6), 0.14, 3.2,
                                   facecolor=colors[si], edgecolor="none"))
            ax.text(1.95, ly, segs[si]["label"], va="center",
                    fontsize=th["font_tick"], color=th["text"])
            ly -= 7.5
        ax.text(0.5, 108, p.get("title", ""), ha="center",
                fontsize=th["font_subtitle"] + 1, fontweight="bold",
                color=th["text"])

    if source:
        fig.text(0.055, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig