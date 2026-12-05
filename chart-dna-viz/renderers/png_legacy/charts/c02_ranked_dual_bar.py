"""C02 — Ranked dual-year bar chart (Exhibit 2, p6).

Horizontal ranked bars: light full bar = future size, dark overlay = current
size; rank badges left; CAGR and growth text columns right.

Data schema:
{
  "rows": [
    {"rank": 1, "name": "Hong Kong", "v_now": 2.9, "v_future": 4.6,
     "cagr": 9, "growth_text": "$284B | 10.7%", "group": "growth"}, ...
  ],
  "now_label": "2025", "future_label": "2030",
  "size_header": "SIZE ($TRILLIONS)", "cagr_header": "CAGR",
  "growth_header": "GROWTH"
}
group: "growth" -> bright green overlay, "mature" (default) -> dark green.
Missing v_future falls back to v_now; NaN values are skipped.
"""
from matplotlib.patches import Rectangle, FancyBboxPatch

from ._common import (load_data, resolve_theme, new_fig, clean_ax, num,
                      fmt_num, fmt_pct, title_block, nice_max)

CHART_ID = "c02_ranked_dual_bar"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           row_height=0.42, source=None, show_legend=True, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme, **theme_overrides)
    rows = d["rows"]
    n = len(rows)
    if figsize is None:
        figsize = (11, 1.6 + row_height * n)
    fig = new_fig(*figsize, theme=th)

    ax = fig.add_axes([0.05, 0.07, 0.90, 0.80])
    clean_ax(ax)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    vmax = max(num(r.get("v_future"), num(r.get("v_now"), 0)) for r in rows)
    bar_x0, bar_x1 = 0.30, 0.66      # axes fraction: bar zone
    cagr_x, growth_x = 0.76, 0.985
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.5, n - 0.2)

    # column headers
    hy = n - 0.05
    ax.text(bar_x0, hy, d.get("size_header", "SIZE") + "  " +
            f'{d.get("now_label", "now")} vs. {d.get("future_label", "future")}',
            fontsize=th["font_note"], color=th["text_muted"],
            fontweight="bold", va="bottom")
    ax.text(cagr_x, hy, d.get("cagr_header", "CAGR"), ha="center",
            fontsize=th["font_note"], color=th["text_muted"],
            fontweight="bold", va="bottom")
    ax.text(growth_x, hy, d.get("growth_header", "GROWTH"), ha="right",
            fontsize=th["font_note"], color=th["text_muted"],
            fontweight="bold", va="bottom")

    scale = (bar_x1 - bar_x0) / nice_max(vmax, 1.02)
    bh = 0.30
    for i, r in enumerate(rows):
        y = n - 1 - i
        v_now = num(r.get("v_now"))
        v_fut = num(r.get("v_future"), v_now)
        color = th["green_bright"] if r.get("group") == "growth" else th["green_dark"]
        # rank badge
        badge = 0.030
        ax.add_patch(Rectangle((0.005, y - badge / 2), badge, badge,
                               facecolor=color, edgecolor="none"))
        ax.text(0.005 + badge / 2, y, str(r.get("rank", i + 1)), ha="center",
                va="center", fontsize=th["font_note"], color="white",
                fontweight="bold")
        ax.text(0.048, y, r.get("name", ""), va="center",
                fontsize=th["font_label"], color=th["text"])
        # future bar (light) then current overlay (dark)
        if v_fut is not None:
            ax.add_patch(Rectangle((bar_x0, y - bh / 2), v_fut * scale, bh,
                                   facecolor=th["gray_200"], edgecolor="none"))
            ax.text(bar_x0 + v_fut * scale + 0.006, y, fmt_num(v_fut),
                    va="center", fontsize=th["font_tick"],
                    color=th["text_muted"])
        if v_now is not None:
            ax.add_patch(Rectangle((bar_x0, y - bh / 2), v_now * scale, bh,
                                   facecolor=color, edgecolor="none"))
            if v_now * scale > 0.045:
                ax.text(bar_x0 + v_now * scale - 0.006, y, fmt_num(v_now),
                        va="center", ha="right", fontsize=th["font_tick"],
                        fontweight="bold", color="white")
            else:
                ax.text(bar_x0 + v_now * scale + 0.006, y + 0.17,
                        fmt_num(v_now), va="center", fontsize=th["font_tick"],
                        fontweight="bold", color=th["text"])
        ax.text(cagr_x, y, fmt_pct(r.get("cagr")), ha="center", va="center",
                fontsize=th["font_value"], fontweight=th["value_weight"],
                color=th["green_dark"])
        ax.text(growth_x, y, r.get("growth_text", ""), ha="right", va="center",
                fontsize=th["font_tick"], color=th["text"])
        if i < n - 1:
            ax.plot([0, 1], [y - 0.5, y - 0.5], color=th["gray_100"], lw=0.7)

    if show_legend:
        handles = [Rectangle((0, 0), 1, 1, facecolor=th["green_dark"]),
                   Rectangle((0, 0), 1, 1, facecolor=th["green_bright"]),
                   Rectangle((0, 0), 1, 1, facecolor=th["gray_200"])]
        fig.legend(handles, ["Mature markets", "Growth markets",
                             d.get("future_label", "future") + " size"],
                   loc="lower center", ncol=3, frameon=False,
                   fontsize=th["font_tick"], bbox_to_anchor=(0.5, 0.035))
    if source:
        fig.text(0.05, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig