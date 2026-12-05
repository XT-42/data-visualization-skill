"""C24 — Growth decomposition stacked bars + KPI circles
(Global Wealth Report 2025, Exhibits 4 & 5).

N 100%-stacked columns (4 green-ramp segments: organic / new advisors / M&A /
market & FX), total growth above each, optional KPI circle (size + CAGR) on top.

Data schema:
{
  "segment_labels": ["Organic growth", "NNA from new advisors", "M&A", "Market and FX"],
  "columns": [
    {"name": "Overall", "total_growth": "+7.2% p.a.",
     "segments": [28, 31, 9, 32],
     "kpi": {"size": "$191T", "cagr": "+6.2% p.a."}}, ...
  ]
}
Segments normalized to 100; bottom->top order. Colors: green_neon, green_bright,
green_pale, green_dark (light->dark going up).
"""
import textwrap

from matplotlib.patches import Rectangle, Circle

from ._common import (load_data, resolve_theme, new_fig, clean_ax, num,
                      title_block)

CHART_ID = "c24_growth_decomposition"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, bar_width=0.5, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_green", **theme_overrides)
    cols = d["columns"]
    n = len(cols)
    seg_labels = d.get("segment_labels",
                       ["Organic growth", "NNA from new advisors", "M&A",
                        "Market and FX"])
    ramp = [th["green_neon"], th["green_bright"], th["green_pale"], th["green_dark"]]
    has_kpi = any(c.get("kpi") for c in cols)
    if figsize is None:
        figsize = (max(8, 1.9 * n), 6.0 + (1.0 if has_kpi else 0))
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.05, 0.10, 0.90, 0.74])
    clean_ax(ax)
    ax.set_xlim(-0.6, n - 0.4)
    ax.set_ylim(0, 130 if has_kpi else 112)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    for i, c in enumerate(cols):
        vals = [max(num(v, 0), 0) for v in c["segments"]]
        tot = sum(vals) or 1
        vals = [v / tot * 100 for v in vals]
        cum = 0
        for si, v in enumerate(vals):
            col = ramp[si % len(ramp)]
            ax.add_patch(Rectangle((i - bar_width / 2, cum), bar_width, v,
                                   facecolor=col, edgecolor=th["bg"], lw=0.8))
            if v >= 6:
                tc = th["green_ink"] if si < 3 else "white"
                ax.text(i, cum + v / 2, f"{round(v)}%", ha="center", va="center",
                        fontsize=th["font_tick"], fontweight="bold", color=tc)
            cum += v
        ax.text(i, 103, c.get("total_growth", ""), ha="center", va="bottom",
                fontsize=th["font_value"], fontweight="bold",
                color=th["green_dark"])
        ax.text(i, -4, "\n".join(textwrap.wrap(c.get("name", ""), 16)),
                ha="center", va="top", fontsize=th["font_tick"],
                color=th["text"])
        if c.get("kpi"):
            k = c["kpi"]
            ax.scatter([i], [118], s=1500, facecolor=th["gray_100"],
                       edgecolor=th["green_bright"], linewidth=1.5, zorder=2)
            ax.text(i, 120, k.get("size", ""), ha="center", va="center",
                    fontsize=th["font_label"], fontweight="bold",
                    color=th["green_dark"])
            ax.text(i, 115, k.get("cagr", ""), ha="center", va="center",
                    fontsize=th["font_note"], color=th["text_muted"])
    # legend right
    ly = 95
    for si, lab in enumerate(seg_labels):
        ax.add_patch(Rectangle((n - 0.45, ly - 1.5), 0.12, 3,
                               facecolor=ramp[si % len(ramp)], edgecolor="none"))
        ax.text(n - 0.28, ly, lab, va="center", fontsize=th["font_note"],
                color=th["text"])
        ly -= 7
    if source:
        fig.text(0.05, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig
