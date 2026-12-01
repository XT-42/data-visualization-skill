"""C12 — Before/after proportional bars (Retail Predictions poster, panel 02).

Two horizontal bars whose lengths are proportional to the values, with period
labels and a direction arrow between them (e.g. 48 minutes -> 18 minutes).

Data schema:
{
  "before": {"label": "2024", "value": 48, "unit": "minutes"},
  "after":  {"label": "mid-2025", "value": 18, "unit": "minutes"},
  "direction": "down",            # "down" | "up" | "auto"
  "caption": "Attackers' breakout time"
}
Colors default to warm gray (before) and pale green (after); override with
before_color / after_color. Values must be >= 0; NaN renders as 0-length.
"""
from matplotlib.patches import Rectangle, FancyArrow

from ._common import (load_data, resolve_theme, new_fig, clean_ax, num,
                      title_block)

CHART_ID = "c12_before_after_bars"


def render(data, theme=None, figsize=(7.5, 3.4), title=None, subtitle=None,
           source=None, before_color=None, after_color=None,
           **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_retail", **theme_overrides)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.05, 0.12, 0.90, 0.66])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    b, a = d["before"], d["after"]
    vb, va = max(num(b.get("value"), 0), 0), max(num(a.get("value"), 0), 0)
    vmax = max(vb, va, 1e-9)
    x0, x1 = 0.20, 0.82
    scale = (x1 - x0) / vmax
    bh = 0.16
    bc = before_color or th["warm_gray"]
    ac = after_color or th["green_pale"]

    if d.get("caption"):
        ax.text(0.0, 0.98, d["caption"], va="top", fontsize=th["font_label"],
                fontweight="bold", color=th["text"])

    for y, v, row, c in ((0.66, vb, b, bc), (0.22, va, a, ac)):
        ax.text(0.0, y, str(row.get("label", "")), va="center",
                fontsize=th["font_label"], fontweight="bold",
                color=th["text"])
        if num(row.get('value')) is not None:
            ax.add_patch(Rectangle((x0, y - bh / 2), v * scale, bh,
                                   facecolor=c, edgecolor="none"))
        unit = row.get("unit", "")
        label = f"{v:g} {unit}".strip() if num(row.get('value')) is not None else '–'
        ax.text(x0 + v * scale + 0.015, y, label,
                va="center", fontsize=th["font_value"] + 1,
                fontweight="bold", color=th["text"])

    direction = d.get("direction", "auto")
    if direction == "auto":
        direction = "down" if va < vb else "up"
    dy = -0.10 if direction == "down" else 0.10
    ax.add_patch(FancyArrow(0.10, 0.52 - dy / 2, 0, dy, width=0.012,
                            head_width=0.035, head_length=0.06,
                            length_includes_head=True,
                            facecolor=th.get("retail_dark", th["green_dark"]),
                            edgecolor="none"))
    if source:
        fig.text(0.05, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig
