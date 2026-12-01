"""C29 — Diverging sentiment bars + net summary blocks (Global Consumer Radar
p2/p3). Horizontal diverging bars around a center axis (left opinion vs right
opinion), grouped by market tier with a dashed separator, plus right-side big
net-percentage / change blocks.

Data schema:
{
  "rows": [{"label": "France", "group": "Developed markets", "left": 5, "right": 72}, ...],
  "left_label": "DISAGREE", "right_label": "AGREE",
  "left_color": "#C4B5A4", "right_color": "#21BF61",
  "summary": [{"label": "Developed markets", "value": "50%", "color": "#D82216"},
              {"label": "Developing markets", "value": "22%", "color": "#F48067"}]
}
left/right are percentages (0-100). Groups separated by a dashed line.
"""
from matplotlib.patches import Rectangle

from ._common import (load_data, resolve_theme, new_fig, clean_ax, num,
                      title_block)

CHART_ID = "c29_diverging_sentiment_bars"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, row_height=0.42, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_consumer", **theme_overrides)
    rows = d["rows"]
    n = len(rows)
    summary = d.get("summary", [])
    if figsize is None:
        figsize = (11.5, 1.6 + row_height * n)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.03, 0.08, 0.94, 0.78])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.6, n + 0.2)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    lc = d.get("left_color") or th["tan"]
    rc = d.get("right_color") or th["green_bright"]
    name_x = 0.0
    center = 0.42
    half = 0.26
    sum_x = 0.74
    vmax = max([max(abs(num(r.get("left"), 0)), abs(num(r.get("right"), 0)))
                for r in rows] + [1])
    scale = half / vmax
    bh = 0.30
    # headers
    ax.text(center - half / 2, n + 0.05, d.get("left_label", ""), ha="center",
            fontsize=th["font_note"], fontweight="bold", color=th["text_muted"])
    ax.text(center + half / 2, n + 0.05, d.get("right_label", ""), ha="center",
            fontsize=th["font_note"], fontweight="bold", color=th["text_muted"])
    ax.plot([center, center], [-0.4, n - 0.3], color=th["tan"], lw=1.0)

    prev_group = None
    for i, r in enumerate(rows):
        y = n - 1 - i
        g = r.get("group")
        if prev_group is not None and g != prev_group:
            ax.plot([0, 0.70], [y + 0.5, y + 0.5], color=th["tan"],
                    lw=0.8, linestyle=(0, (3, 2)))
        prev_group = g
        ax.text(name_x, y, r.get("label", ""), va="center",
                fontsize=th["font_label"], color=th["text"])
        lv, rv = abs(num(r.get("left"), 0)), num(r.get("right"), 0)
        ax.add_patch(Rectangle((center - lv * scale, y - bh / 2), lv * scale,
                               bh, facecolor=lc, edgecolor="none"))
        ax.add_patch(Rectangle((center, y - bh / 2), rv * scale, bh,
                               facecolor=rc, edgecolor="none"))
        ax.text(center - lv * scale - 0.01, y, f"{lv:g}" if num(r.get('left')) is not None else '–', ha="right",
                va="center", fontsize=th["font_tick"], color=th["text"])
        ax.text(center + rv * scale + 0.01, y, f"{rv:g}" if num(r.get('right')) is not None else '–', ha="left",
                va="center", fontsize=th["font_tick"], color=th["text"])

    # summary blocks
    if summary:
        ns = len(summary)
        bh2 = (n - 0.4) / ns
        for j, s in enumerate(summary):
            y1 = n - 0.2 - j * bh2
            ax.add_patch(Rectangle((sum_x, y1 - bh2 + 0.08), 0.24, bh2 - 0.16,
                                   facecolor=s.get("color", th["red"]),
                                   edgecolor="none"))
            ax.text(sum_x + 0.12, y1 - bh2 / 2 + 0.06, s.get("value", ""),
                    ha="center", va="center", fontsize=th["font_title"] + 2,
                    fontweight="bold", color="white")
            ax.text(sum_x + 0.12, y1 - bh2 + 0.16, s.get("label", ""),
                    ha="center", va="bottom", fontsize=th["font_note"],
                    color="white")
    if source:
        fig.text(0.03, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig
