"""C15 — Ranked horizontal bars with top highlight (Retail poster, panel 05).

Single-series horizontal ranking: the highlighted item (default: max value)
gets the bright accent color, all others a muted warm gray. Labels left,
values at bar ends.

Data schema:
{
  "items": [{"label": "In-store experience or events", "value": 79}, ...],
  "highlight": "max",        # "max" | integer index | null
  "unit": "%",
  "sort": false              # true -> sort descending by value
}
None/NaN values render as '-' with no bar.
"""
from matplotlib.patches import Rectangle

from ._common import (load_data, resolve_theme, new_fig, clean_ax, num,
                      title_block)

CHART_ID = "c15_highlight_ranked_bars"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, row_height=0.42, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_retail", **theme_overrides)
    items = list(d["items"])
    if d.get("sort"):
        items.sort(key=lambda it: -(num(it.get("value"), 0)))
    n = len(items)
    if figsize is None:
        figsize = (9.5, 1.3 + row_height * n)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.04, 0.07, 0.92, 0.78])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.5, n - 0.2)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    highlight = d.get("highlight", "max")
    if highlight == "max":
        hi = max(range(n), key=lambda i: num(items[i].get("value"), -1e18))
    elif isinstance(highlight, int):
        hi = highlight
    else:
        hi = None
    vmax = max([num(it.get("value"), 0) for it in items] + [1])
    unit = d.get("unit", "")
    x0, x1 = 0.30, 0.88
    scale = (x1 - x0) / vmax
    bh = 0.30

    for i, it in enumerate(items):
        y = n - 1 - i
        v = num(it.get("value"))
        ax.text(0.0, y, str(it.get("label", "")), va="center",
                fontsize=th["font_label"], color=th["text"])
        if v is not None:
            c = th["green_bright"] if i == hi else th["warm_gray"]
            ax.add_patch(Rectangle((x0, y - bh / 2), max(v * scale, 0.004),
                                   bh, facecolor=c, edgecolor="none"))
            ax.text(x0 + v * scale + 0.012, y, f"{v:g}{unit}", va="center",
                    fontsize=th["font_value"], fontweight="bold",
                    color=th["text"])
        else:
            ax.text(x0 + 0.012, y, "–", va="center",
                    fontsize=th["font_value"], color=th["text_muted"])
    if source:
        fig.text(0.04, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig