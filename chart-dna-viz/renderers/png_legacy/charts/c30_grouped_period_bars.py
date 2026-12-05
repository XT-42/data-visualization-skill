"""C30 — Multi-period grouped bars + summary blocks (Consumer Radar p4/p7;
AI Value Gap p6). Vertical bars grouped by category, one bar per period
(green ramp), optional highlight box + growth badge, optional bottom summary
blocks.

Data schema:
{
  "periods": ["Sep 2024", "Nov 2025"],
  "period_colors": ["#197A56", "#21BF61"],
  "items": [{"label": "France", "values": [3, 28], "highlight": false,
             "growth": "+50%"}, ...],
  "summary": [{"label": "Developed countries", "value": "84%", "color": "#D82216"}, ...]
}
None/NaN values skipped. Auto y-range.
"""
import textwrap

from matplotlib.patches import Rectangle, FancyBboxPatch

from ._common import (load_data, resolve_theme, new_fig, clean_ax, num,
                      title_block)

CHART_ID = "c30_grouped_period_bars"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, bar_width=0.30, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_consumer", **theme_overrides)
    items = d["items"]
    periods = d["periods"]
    np_ = len(periods)
    n = len(items)
    summary = d.get("summary", [])
    pcolors = d.get("period_colors") or [th["green_bright"], th["green_dark"],
                                         th["green_ink"]]
    if figsize is None:
        figsize = (max(8, 1.25 * n), 5.4 + (0.9 if summary else 0))
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.05, 0.22 if summary else 0.14, 0.90,
                       0.62 if summary else 0.72])
    clean_ax(ax)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    vals = [num(v) for it in items for v in it["values"]]
    vmax = max([v for v in vals if v is not None] + [1])
    ax.set_xlim(-0.6, n - 0.4)
    ax.set_ylim(0, vmax * 1.22)
    ax.plot([-0.5, n - 0.5], [0, 0], color=th["tan"], lw=0.9)
    gw = bar_width * np_
    for i, it in enumerate(items):
        if it.get("highlight"):
            ax.add_patch(FancyBboxPatch((i - gw / 2 - 0.08, -0.02 * vmax),
                         gw + 0.16, vmax * 1.12,
                         boxstyle="round,pad=0.01,rounding_size=0.03",
                         facecolor=th["pale_green"], edgecolor="none", zorder=0))
        for j, v in enumerate(it["values"][:np_]):
            vv = num(v)
            x = i - gw / 2 + j * bar_width + bar_width / 2
            if vv is None:
                continue
            ax.add_patch(Rectangle((x - bar_width / 2 + 0.01, 0),
                                   bar_width - 0.02, vv,
                                   facecolor=pcolors[j % len(pcolors)],
                                   edgecolor="none", zorder=2))
            ax.text(x, vv + 0.02 * vmax, f"{vv:g}", ha="center", va="bottom",
                    fontsize=th["font_note"], fontweight="bold",
                    color=th["text"], zorder=3)
        ax.text(i, -0.05 * vmax, "\n".join(textwrap.wrap(it.get("label", ""), 12)),
                ha="center", va="top", fontsize=th["font_tick"],
                color=th["text"])
        if it.get("growth"):
            ax.text(i, vmax * 1.13, it["growth"], ha="center", va="bottom",
                    fontsize=th["font_note"], fontweight="bold",
                    color=th["tan_deep"])
    # period legend
    lx = 0.0
    for j, p in enumerate(periods):
        ax.add_patch(Rectangle((lx, -0.20 * vmax), 0.12, 0.04 * vmax,
                               facecolor=pcolors[j % len(pcolors)], edgecolor="none"))
        ax.text(lx + 0.16, -0.18 * vmax, p, va="center",
                fontsize=th["font_note"], color=th["text_muted"])
        lx += 0.16 + 0.012 * len(p) + 0.05
    # summary blocks
    if summary:
        sax = fig.add_axes([0.05, 0.04, 0.90, 0.14])
        clean_ax(sax)
        sax.set_xlim(0, 1)
        sax.set_ylim(0, 1)
        ns = len(summary)
        for j, s in enumerate(summary):
            w = 1 / ns
            sax.add_patch(Rectangle((j * w + 0.01, 0.05), w - 0.02, 0.9,
                                    facecolor=s.get("color", th["red"]),
                                    edgecolor="none"))
            sax.text(j * w + w / 2, 0.62, s.get("value", ""), ha="center",
                     va="center", fontsize=th["font_title"] + 2,
                     fontweight="bold", color="white")
            sax.text(j * w + w / 2, 0.22, s.get("label", ""), ha="center",
                     va="center", fontsize=th["font_note"], color="white")
    if source:
        fig.text(0.05, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig