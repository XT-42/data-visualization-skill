"""C26 — Revenue forecast stacked columns + split CAGR circles
(Global Payments Report 2026, Exhibit 1).

Per region: three stacked columns (e.g. 2019 / 2025 / 2030) split into
transaction (green) and non-transaction (gray) revenues, total above each,
growth-% arrows between columns, and two split half-circle CAGR gauges
(upper = non-transaction, lower = transaction) for the two periods.

Data schema:
{
  "years": ["2019", "2025", "2030"],
  "periods": ["2019-2025", "2025-2030"],
  "regions": [
    {"name": "Global",
     "txn": [782, 1200, 1532], "non": [499, 770, 1034],
     "growth": [7, 5],
     "cagr": [[8, 7], [6, 5]]},   # each pair = [upper(non), lower(txn)]
    ...
  ]
}
"""
import math

from matplotlib.patches import Rectangle, Wedge, FancyArrowPatch

from ._common import (load_data, resolve_theme, new_fig, clean_ax, num,
                      title_block)

CHART_ID = "c26_forecast_stacked_cagr"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, row_height=1.0, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_payments", **theme_overrides)
    regions = d["regions"]
    years = d.get("years", ["2019", "2025", "2030"])
    periods = d.get("periods", ["2019-2025", "2025-2030"])
    n = len(regions)
    ny = len(years)
    if figsize is None:
        figsize = (12.5, 1.6 + row_height * n)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.03, 0.06, 0.94, 0.80])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, n)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    gmax = max([sum([num(t, 0), num(nn, 0)]) for r in regions
                for t, nn in zip(r["txn"], r["non"])] + [1])
    name_w = 0.10
    bar_zone = (0.12, 0.60)
    cagr_zone = (0.66, 0.98)
    bw = 0.045
    rh = 1.0
    for i, r in enumerate(regions):
        yc = n - 1 - i + 0.5
        ax.text(0.0, yc, r["name"], va="center", fontsize=th["font_label"],
                fontweight="bold", color=th["text"])
        totals = [num(t, 0) + num(nn, 0) for t, nn in zip(r["txn"], r["non"])]
        xs = []
        for j in range(ny):
            xx = bar_zone[0] + (bar_zone[1] - bar_zone[0]) * j / max(ny - 1, 1)
            xs.append(xx)
            h = 0.62 * totals[j] / gmax
            ht = 0.62 * num(r["txn"][j], 0) / gmax
            hn = h - ht
            base = yc - 0.30
            ax.add_patch(Rectangle((xx - bw / 2, base), bw, ht,
                                   facecolor=th["green_bright"], edgecolor="none"))
            ax.add_patch(Rectangle((xx - bw / 2, base + ht), bw, hn,
                                   facecolor=th["gray_200"], edgecolor="none"))
            ax.text(xx, base + h + 0.02, f"{totals[j]:,.0f}", ha="center",
                    va="bottom", fontsize=th["font_note"], fontweight="bold",
                    color=th["text"])
            ax.text(xx, base - 0.04, years[j], ha="center", va="top",
                    fontsize=th["font_note"] - 0.5, color=th["text_muted"])
        # growth arrows between columns
        for j, g in enumerate(r.get("growth", [])):
            if j < len(xs) - 1:
                xm = (xs[j] + xs[j + 1]) / 2
                ax.text(xm, yc + 0.30, f"{num(g, 0):g}%", ha="center",
                        va="center", fontsize=th["font_note"],
                        color=th["green_dark"], fontweight="bold")
        # split CAGR circles
        for j, pair in enumerate(r.get("cagr", [])):
            xx = cagr_zone[0] + (cagr_zone[1] - cagr_zone[0]) * (j + 0.5) / max(len(periods), 1)
            rad = 0.16
            upper, lower = num(pair[0], 0), num(pair[1], 0)
            ax.add_patch(Wedge((xx, yc), rad, 0, 180, width=rad,
                               facecolor=th["gray_200"], edgecolor="none"))
            ax.add_patch(Wedge((xx, yc), rad, 180, 360, width=rad,
                               facecolor=th["green_bright"], edgecolor="none"))
            ax.text(xx, yc + rad * 0.45, f"{upper:g}", ha="center", va="center",
                    fontsize=th["font_note"], fontweight="bold", color=th["text"])
            ax.text(xx, yc - rad * 0.45, f"{lower:g}", ha="center", va="center",
                    fontsize=th["font_note"], fontweight="bold", color="white")
    # period headers
    for j, p in enumerate(periods):
        xx = cagr_zone[0] + (cagr_zone[1] - cagr_zone[0]) * (j + 0.5) / max(len(periods), 1)
        ax.text(xx, n - 0.05, "CAGR " + p, ha="center", va="bottom",
                fontsize=th["font_note"], fontweight="bold",
                color=th["text_muted"])
    if source:
        fig.text(0.03, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig