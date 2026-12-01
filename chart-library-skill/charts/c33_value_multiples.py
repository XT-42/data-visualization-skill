"""C33 — Value multiples bars (AI Value Gap, Exhibit 1 right panel).

Horizontal bars showing how many times (Nx) future-built firms outperform
laggards on each metric. Bar length proportional to the multiple; "Nx" label
at the bar end.

Data schema:
{
  "items": [{"label": "Revenue growth", "multiple": 1.7},
            {"label": "Three-year TSR", "multiple": 3.6}, ...],
  "unit": "x", "color": "#21BF61",
  "baseline_label": "Future-built vs. laggards"
}
"""
from matplotlib.patches import Rectangle

from ._common import (load_data, resolve_theme, new_fig, clean_ax, num,
                      title_block)

CHART_ID = "c33_value_multiples"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, row_height=0.5, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_consumer", **theme_overrides)
    items = d["items"]
    n = len(items)
    unit = d.get("unit", "x")
    color = d.get("color") or th["green_bright"]
    if figsize is None:
        figsize = (8.5, 1.5 + row_height * n)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.04, 0.10, 0.92, 0.76])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.5, n + 0.1)
    if title or subtitle:
        title_block(fig, title, subtitle, th)
    if d.get("baseline_label"):
        ax.text(0.30, n + 0.0, d["baseline_label"], fontsize=th["font_note"],
                fontweight="bold", color=th["text_muted"])

    vmax = max([num(it.get("multiple"), 0) for it in items] + [1])
    x0, x1 = 0.30, 0.86
    scale = (x1 - x0) / (vmax * 1.12)
    bh = 0.34
    for i, it in enumerate(items):
        y = n - 1 - i
        m = num(it.get("multiple"), 0)
        ax.text(0.0, y, it.get("label", ""), va="center",
                fontsize=th["font_label"], color=th["text"])
        if num(it.get('multiple')) is not None:
            ax.add_patch(Rectangle((x0, y - bh / 2), m * scale, bh,
                                   facecolor=color, edgecolor="none"))
        ax.text(x0 + m * scale + 0.012, y, f"{m:g}{unit}" if num(it.get('multiple')) is not None else '–', va="center",
                fontsize=th["font_value"] + 1, fontweight="bold",
                color=th["green_dark"])
    if source:
        fig.text(0.04, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig
