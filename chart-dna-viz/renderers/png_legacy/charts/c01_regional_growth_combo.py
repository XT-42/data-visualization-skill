"""C01 — Regional growth combo (Exhibit 1, p5).

Grouped vertical bars (US$ vs local-currency growth) + CAGR dot pairs
+ optional grid of per-region data tables.

ASSUMPTION: the original light-gray world-map silhouette background is
replaced by a plain light band (original map vector not extractable).

Data schema (dict / JSON):
{
  "regions": [
    {"name": "Global", "usd": 10.7, "local": 7.4,
     "cagr_usd": 7, "cagr_local": 7}, ...
  ],
  "tables": [                       # optional, used when show_tables=True
    {"region": "Global",
     "rows": [
       {"asset": "Financial assets", "y2024": 300.5, "y2025": 332.7,
        "y2030": 457.1, "growth": 10.7, "cagr": 7}, ...
     ]}, ...
  ],
  "table_years": ["2024", "2025", "2030"]   # optional column headers
}
All numeric fields tolerate None/NaN (skipped gracefully).
"""
import math

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

from ._common import (load_data, resolve_theme, new_fig, clean_ax, num,
                      fmt_num, fmt_pct, wrap, nice_max)

CHART_ID = "c01_regional_growth_combo"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           show_tables=True, bar_width=0.32, value_decimals=1,
           table_columns=2, source=None, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme, **theme_overrides)
    regions = d["regions"]
    n = len(regions)
    tables = d.get("tables") or []
    years = d.get("table_years", ["2024", "2025", "2030"])

    has_tables = show_tables and len(tables) > 0
    n_trows = math.ceil(len(tables) / table_columns) if has_tables else 0
    if figsize is None:
        figsize = (12, 4.6 + 2.35 * n_trows)
    fig = new_fig(*figsize, theme=th)

    top_h = 4.6 / figsize[1]
    y_title = 0.985
    if subtitle or title:
        from ._common import title_block
        title_block(fig, title, subtitle, th)
        top_h -= 0.06

    # ---------------- top panel: bars + CAGR dots ----------------
    ax = fig.add_axes([0.055, 1 - top_h, 0.89, top_h - 0.04])
    clean_ax(ax)

    vmax = max([num(r.get("usd"), 0) for r in regions] +
               [num(r.get("local"), 0) for r in regions] + [1])
    vmin = min([num(r.get("usd"), 0) for r in regions] +
               [num(r.get("local"), 0) for r in regions] + [0])
    # simplified background band (assumption, replaces world map)
    ax.add_patch(Rectangle((-0.6, -0.55 * vmax), n + 0.2, 1.75 * vmax,
                           facecolor=th["gray_100"], edgecolor="none", zorder=0))
    ax.set_xlim(-0.7, n - 0.3)
    name_y = -0.06 * vmax if vmin >= 0 else vmin - 0.12 * vmax
    dot_y = name_y - 0.32 * vmax
    ax.set_ylim(dot_y - 0.22 * vmax, nice_max(vmax, 1.18))
    ax.plot([-0.6, n - 0.4], [0, 0], color=th["gray_300"], lw=0.8, zorder=1)

    # dot radius in points -> data units (keep circles round despite aspect)
    ax_w_pt = 0.89 * figsize[0] * 72
    ax_h_pt = (top_h - 0.04) * figsize[1] * 72
    x_range = n + 0.4
    y_range = ax.get_ylim()[1] - ax.get_ylim()[0]
    from matplotlib.patches import Ellipse
    for i, r in enumerate(regions):
        usd, loc = num(r.get("usd")), num(r.get("local"))
        for off, v, c in ((-bar_width / 2 - 0.02, usd, th["green_dark"]),
                          (bar_width / 2 + 0.02, loc, th["green_bright"])):
            if v is None:
                continue
            ax.add_patch(Rectangle((i + off - bar_width / 2, 0), bar_width, v,
                                   facecolor=c, edgecolor="none", zorder=2))
            if v >= 0:
                ax.text(i + off, v + 0.025 * vmax, fmt_num(v, value_decimals),
                        ha="center", va="bottom", fontsize=th["font_value"],
                        fontweight=th["value_weight"], color=th["text"])
            else:
                ax.text(i + off, v - 0.025 * vmax, fmt_num(v, value_decimals),
                        ha="center", va="top", fontsize=th["font_value"],
                        fontweight=th["value_weight"], color=th["text"])
        ax.text(i, name_y, wrap(r.get("name", ""), 12), ha="center",
                va="top", fontsize=th["font_label"], color=th["text"])
        # CAGR dot pair (diameter ~ value, like original)
        for off, key, c in ((-0.17, "cagr_usd", th["green_dark"]),
                            (0.17, "cagr_local", th["green_bright"])):
            cv = num(r.get(key))
            if cv is None:
                continue
            r_pt = 6.0 * (0.55 + 0.45 * cv / 9.0)
            dx = 2 * r_pt / ax_w_pt * x_range
            dy = 2 * r_pt / ax_h_pt * y_range
            ax.add_patch(Ellipse((i + off, dot_y), dx, dy, facecolor=c,
                                 edgecolor="none", zorder=3))
            ax.text(i + off, dot_y, fmt_pct(cv), ha="center", va="center",
                    fontsize=th["font_note"] + 0.5, color="white",
                    fontweight="bold", zorder=4)

    # legend (figure level, below the top panel)
    handles = [
        Rectangle((0, 0), 1, 1, facecolor=th["green_dark"]),
        Rectangle((0, 0), 1, 1, facecolor=th["green_bright"]),
    ]
    fig.legend(handles, ["US$", "Local currency"], loc="upper left",
               bbox_to_anchor=(0.055, 1 - top_h + 0.005), frameon=False,
               fontsize=th["font_tick"], ncol=2)
    fig.text(0.945, 1 - top_h - 0.008,
             "Expected growth CAGR:  ● US$   ● Local",
             ha="right", va="top", fontsize=th["font_tick"],
             color=th["text_muted"])

    # ---------------- bottom: data tables ----------------
    if has_tables:
        t_top = 1 - top_h - 0.035
        t_h = (t_top - 0.03) / n_trows
        t_w = 0.89 / table_columns
        for k, t in enumerate(tables):
            cx = k % table_columns
            cy = k // table_columns
            tax = fig.add_axes([0.055 + cx * t_w + 0.008,
                                t_top - (cy + 1) * t_h + 0.012,
                                t_w - 0.03, t_h - 0.03])
            _draw_table(tax, t, years, th)

    if source:
        fig.text(0.055, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig


def _draw_table(ax, t, years, th):
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    rows = t.get("rows", [])
    n = len(rows) + 1
    rh = 1.0 / (n + 0.6)
    # header band (neon green like original)
    ax.add_patch(Rectangle((0, 1 - rh), 1, rh, facecolor=th["green_neon"],
                           edgecolor="none"))
    ax.text(0.01, 1 - rh / 2, t.get("region", ""), va="center",
            fontsize=th["font_label"], fontweight="bold", color=th["green_ink"])
    cols = [(0.46, years[0]), (0.60, years[1]), (0.74, years[2]),
            (0.87, "Growth"), (0.97, "CAGR")]
    for x, lab in cols:
        ax.text(x, 1 - rh / 2, lab, va="center", ha="right",
                fontsize=th["font_note"], fontweight="bold",
                color=th["green_ink"])
    for j, row in enumerate(rows):
        y = 1 - (j + 1.5) * rh
        if j % 2 == 0:
            ax.add_patch(Rectangle((0, y - rh / 2), 1, rh,
                                   facecolor=th["gray_100"], edgecolor="none"))
        ax.text(0.01, y, row.get("asset", ""), va="center",
                fontsize=th["font_note"] + 0.5, color=th["text"])
        vals = [fmt_num(row.get("y2024")), fmt_num(row.get("y2025")),
                fmt_num(row.get("y2030")), fmt_pct(row.get("growth"), 1),
                fmt_pct(row.get("cagr"))]
        for (x, _), v in zip(cols, vals):
            ax.text(x, y, v, va="center", ha="right",
                    fontsize=th["font_note"] + 0.5, color=th["text"])