"""C27 — Indexed multi-line TSR benchmark (Global Payments Report 2026, Ex 3).

Multi-series line chart rebased to 100 at the first period, with a right-side
legend table listing each series' average annual TSR (%). Custom series colors.

Data schema:
{
  "base_label": "TSR INDEX: JUNE 2022 = 100",
  "periods": ["June 2022", "June 2023", "June 2024", "June 2025", "June 2026"],
  "series": [
    {"name": "Buy now, pay later", "color": "#038C8C",
     "values": [100, 86, 276, 1545, 1287], "annual_tsr": 88}, ...
  ]
}
Values are index levels (already rebased). None/NaN points are skipped.
"""
import math

from matplotlib.patches import Rectangle

from ._common import (load_data, resolve_theme, new_fig, num, title_block)

CHART_ID = "c27_tsr_index_lines"


def render(data, theme=None, figsize=(12, 6.2), title=None, subtitle=None,
           source=None, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_payments", **theme_overrides)
    periods = d["periods"]
    series = d["series"]
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.06, 0.12, 0.62, 0.74])
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    allv = [num(v) for s in series for v in s["values"] if num(v) is not None]
    vmax = max(allv + [100])
    vmax = math.ceil(vmax / 100) * 100
    ax.set_xlim(-0.15, len(periods) - 0.85)
    ax.set_ylim(0, vmax * 1.05)
    ax.set_facecolor(th["bg"])
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(th["gray_300"])
    ax.tick_params(labelsize=th["font_tick"], colors=th["text_muted"])
    ax.set_xticks(range(len(periods)))
    ax.set_xticklabels([p.replace(" ", "\n") for p in periods],
                       fontsize=th["font_tick"])
    step = max(100, round(vmax / 8 / 100) * 100)
    ax.set_yticks(range(0, int(vmax) + 1, step))
    ax.grid(axis="y", color=th["gray_100"], lw=0.7)
    ax.set_axisbelow(True)
    ax.text(0.0, 1.02, d.get("base_label", ""), transform=ax.transAxes,
            fontsize=th["font_note"], fontweight="bold", color=th["text_muted"])

    cycle = th.get("series", [])
    for si, s in enumerate(series):
        col = s.get("color") or cycle[si % len(cycle)]
        xs, ys = [], []
        for j, v in enumerate(s["values"]):
            vv = num(v)
            if vv is not None:
                xs.append(j)
                ys.append(vv)
        ax.plot(xs, ys, color=col, lw=1.8, label=s["name"])

    # right legend table
    lax = fig.add_axes([0.72, 0.12, 0.26, 0.74])
    lax.set_xlim(0, 1)
    lax.set_ylim(0, 1)
    lax.axis("off")
    lax.text(0.0, 0.98, "Average annual TSR (%)", fontsize=th["font_note"],
             fontweight="bold", color=th["text_muted"], va="top")
    ns = len(series)
    top, bot = 0.90, 0.02
    rh = (top - bot) / ns
    order = sorted(range(ns), key=lambda i: -(num(series[i].get("annual_tsr"), 0)))
    for k, i in enumerate(order):
        s = series[i]
        col = s.get("color") or cycle[i % len(cycle)]
        yy = top - (k + 0.5) * rh
        lax.add_patch(Rectangle((0.0, yy - 0.012), 0.05, 0.024, facecolor=col,
                                edgecolor="none"))
        lax.text(0.08, yy, s["name"], va="center", fontsize=th["font_tick"],
                 color=th["text"])
        tsr = num(s.get("annual_tsr"))
        lax.text(0.98, yy, f"{tsr:g}" if tsr is not None else "–", va="center",
                 ha="right", fontsize=th["font_value"], fontweight="bold",
                 color=th["text"])
    if source:
        fig.text(0.06, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig