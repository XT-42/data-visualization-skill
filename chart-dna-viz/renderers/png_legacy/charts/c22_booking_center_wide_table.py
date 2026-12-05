"""C22 — Booking-center wide table with multi-year size trajectory
(Global Wealth Report 2025, Exhibit 2).

Wide table: rank badge + center name + mini slope of sizes across years +
absolute growth ($B) + growth (%) + CAGR + top source region. Mature vs
growth markets are color-coded.

Data schema:
{
  "years": ["2019", "2024", "2029"],
  "rows": [
    {"name": "Switzerland", "group": "mature",
     "sizes": {"2019": 2.3, "2024": 2.7, "2029": 3.4},
     "growth_abs": 154, "growth_pct": 6.0, "cagr": 4.6,
     "top_source": "Western Europe"}, ...
  ]
}
sizes may omit years (slope uses whatever is present). None/NaN tolerated.
"""
from matplotlib.patches import Rectangle

from ._common import (load_data, resolve_theme, new_fig, clean_ax, num,
                      title_block)

CHART_ID = "c22_booking_center_wide_table"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, row_height=0.46, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_green", **theme_overrides)
    rows = d["rows"]
    years = d.get("years", ["2019", "2024", "2029"])
    n = len(rows)
    if figsize is None:
        figsize = (12.5, 1.7 + row_height * n)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.03, 0.07, 0.94, 0.78])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.6, n + 0.1)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    # column anchors
    x_rank, x_name = 0.005, 0.035
    x_slope0, x_slope1 = 0.235, 0.375
    x_gabs, x_gpct, x_cagr, x_src = 0.46, 0.55, 0.64, 0.72
    # headers
    hy = n + 0.0
    ax.text(x_slope0, hy, "SIZE ($T)", fontsize=th["font_note"],
            fontweight="bold", color=th["text_muted"])
    for j, yr in enumerate(years):
        xx = x_slope0 + (x_slope1 - x_slope0) * j / max(len(years) - 1, 1)
        ax.text(xx, hy - 0.28, yr, ha="center", fontsize=th["font_note"],
                color=th["text_muted"])
    ax.text(x_gabs, hy, "GROWTH", ha="center", fontsize=th["font_note"],
            fontweight="bold", color=th["text_muted"])
    ax.text(x_gabs, hy - 0.28, "$B", ha="center", fontsize=th["font_note"],
            color=th["text_muted"])
    ax.text(x_gpct, hy - 0.28, "%", ha="center", fontsize=th["font_note"],
            color=th["text_muted"])
    ax.text(x_cagr, hy, "CAGR", ha="center", fontsize=th["font_note"],
            fontweight="bold", color=th["text_muted"])
    ax.text(x_src, hy, "TOP SOURCE", fontsize=th["font_note"],
            fontweight="bold", color=th["text_muted"])

    smax = max([num(v) for r in rows for v in r.get("sizes", {}).values()
                if num(v) is not None] + [1])
    for i, r in enumerate(rows):
        y = n - 1 - i
        col = th["green_bright"] if r.get("group") == "growth" else th["green_dark"]
        ax.add_patch(Rectangle((x_rank, y - 0.13), 0.022, 0.26, facecolor=col,
                               edgecolor="none"))
        ax.text(x_rank + 0.011, y, str(i + 1), ha="center", va="center",
                fontsize=th["font_note"], color="white", fontweight="bold")
        ax.text(x_name, y, r.get("name", ""), va="center",
                fontsize=th["font_label"], color=th["text"])
        # mini slope
        sizes = r.get("sizes", {})
        pts = []
        for j, yr in enumerate(years):
            v = num(sizes.get(yr))
            if v is not None:
                xx = x_slope0 + (x_slope1 - x_slope0) * j / max(len(years) - 1, 1)
                yy = y - 0.16 + 0.32 * v / smax
                pts.append((xx, yy))
        if len(pts) >= 2:
            ax.plot([p[0] for p in pts], [p[1] for p in pts], color=col, lw=1.6)
        for (xx, yy), yr in zip(pts, [yr for yr in years if num(sizes.get(yr)) is not None]):
            ax.add_patch(Rectangle((xx - 0.004, yy - 0.02), 0.008, 0.04,
                                   facecolor=col, edgecolor="none"))
            ax.text(xx, yy + 0.06, f"{num(sizes[yr]):g}", ha="center",
                    fontsize=th["font_note"] - 0.5, color=th["text_muted"])
        ga = num(r.get("growth_abs"))
        ax.text(x_gabs, y, f"{ga:g}" if ga is not None else "–", ha="center",
                va="center", fontsize=th["font_value"], fontweight="bold",
                color=th["text"])
        gp = num(r.get("growth_pct"))
        ax.text(x_gpct, y, f"{gp:g}" if gp is not None else "–", ha="center",
                va="center", fontsize=th["font_tick"], color=th["text"])
        cg = num(r.get("cagr"))
        ax.text(x_cagr, y, f"{cg:g}%" if cg is not None else "–", ha="center",
                va="center", fontsize=th["font_tick"], color=th["green_dark"],
                fontweight="bold")
        ax.text(x_src, y, r.get("top_source", ""), va="center",
                fontsize=th["font_tick"], color=th["text"])
        if i < n - 1:
            ax.plot([0, 1], [y - 0.5, y - 0.5], color=th["gray_100"], lw=0.7)
    # legend
    handles = [Rectangle((0, 0), 1, 1, facecolor=th["green_dark"]),
               Rectangle((0, 0), 1, 1, facecolor=th["green_bright"])]
    fig.legend(handles, ["Mature markets", "Growth markets"], loc="lower center",
               ncol=2, frameon=False, fontsize=th["font_tick"],
               bbox_to_anchor=(0.5, 0.025))
    if source:
        fig.text(0.03, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig