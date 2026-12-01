"""C14 — Donut progress gauges (Retail Predictions poster, panel 04).

Row of N ring gauges: colored arc = percentage, light track = remainder,
big percentage in the center, wrapped caption below.

Data schema:
{
  "gauges": [
    {"value": 77, "label": "Share of American ChatGPT users ...",
     "color": "#21BF61"},
    {"value": 64, "label": "Share of US shoppers ...", "color": "#0977D7"}
  ]
}
Values clamped to 0-100; missing values display a dash. Colors cycle through
[green_bright, blue, coral, purple, orange] unless specified per gauge.
"""
import math
import textwrap

from matplotlib.patches import Wedge

from ._common import load_data, resolve_theme, new_fig, clean_ax, num, title_block

CHART_ID = "c14_donut_gauges"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, inner_ratio=0.58, caption_width=26,
           **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_retail", **theme_overrides)
    gauges = d["gauges"]
    n = len(gauges)
    if figsize is None:
        figsize = (3.2 * n, 4.2)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.03, 0.06, 0.94, 0.78])
    clean_ax(ax)
    ax.set_xlim(0, n)
    ax.set_ylim(0, 1.30)
    ax.set_aspect("equal")
    ax.set_xlim(0, n)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    cycle = [th["green_bright"], th["blue"], th["coral"], th["purple"],
             th["orange"]]
    R = 0.30
    for i, g in enumerate(gauges):
        xc = i + 0.5
        yc = 0.82
        raw = num(g.get("value"))
        v = min(max(raw, 0), 100) if raw is not None else 0
        color = g.get("color") or cycle[i % len(cycle)]
        ax.add_patch(Wedge((xc, yc), R, 0, 360, width=R * (1 - inner_ratio),
                           facecolor=th["track"], edgecolor="none"))
        if v > 0:
            ax.add_patch(Wedge((xc, yc), R, 90 - 3.6 * v, 90,
                               width=R * (1 - inner_ratio),
                               facecolor=color, edgecolor="none"))
        ax.text(xc, yc, f"{v:g}%" if raw is not None else "–", ha="center", va="center",
                fontsize=th["font_title"] + 5, fontweight="bold",
                color=th["text"])
        ax.text(xc, 0.40, "\n".join(textwrap.wrap(g.get("label", ""),
                                                  caption_width)),
                ha="center", va="top", fontsize=th["font_tick"],
                color=th["text"], linespacing=1.35)
    if source:
        fig.text(0.03, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig
