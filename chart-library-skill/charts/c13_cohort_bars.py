"""C13 — Single-accent vertical bars (Retail Predictions panel 03; also covers
Payments TSR bars p7 and merchant-adoption bars p17).

Vertical bars with value labels and category labels below (optional sublabel).
Supports NEGATIVE values (bars extend below a zero baseline), an optional
`highlight` index (accent color, others muted), and a `benchmark` reference
line. One accent color by default.

Data schema:
{
  "items": [{"label": "Gen Z", "sublabel": "(18-27)", "value": 9}, ...],
  "color": "#F48067",
  "highlight": null,            # index -> that bar accent, others gray
  "muted_color": "#D4D4D4",
  "benchmark": null,            # numeric -> dashed reference line + label
  "benchmark_label": "S&P 500",
  "unit": "%",
  "legend": "Very uncomfortable"
}
None/NaN values render as '-' with no bar. Auto y-range spans negatives.
"""
from matplotlib.patches import Rectangle

from ._common import (load_data, resolve_theme, new_fig, clean_ax, num,
                      title_block)

CHART_ID = "c13_cohort_bars"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, bar_width=0.55, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_retail", **theme_overrides)
    items = d["items"]
    n = len(items)
    if figsize is None:
        figsize = (max(5.5, 1.35 * n), 4.8)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.06, 0.22, 0.88, 0.62])
    clean_ax(ax)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    color = d.get("color") or th.get("coral", th["green_bright"])
    muted = d.get("muted_color") or th["gray_200"]
    hi = d.get("highlight")
    unit = d.get("unit", "")
    vals = [num(it.get("value")) for it in items]
    present = [v for v in vals if v is not None]
    bench = num(d.get("benchmark"))
    domain = present + ([bench] if bench is not None else [])
    vmax = max(domain + [1])
    vmin = min(domain + [0])
    span = (vmax - vmin) or 1
    top = vmax + 0.16 * span
    bot = vmin - 0.16 * span if vmin < 0 else -0.16 * span
    ax.set_xlim(-0.6, n - 0.4)
    ax.set_ylim(bot, top)
    ax.plot([-0.5, n - 0.5], [0, 0], color=th["gray_500"], lw=0.9)

    bench = num(d.get("benchmark"))
    if bench is not None:
        ax.plot([-0.5, n - 0.5], [bench, bench], color=th["gray_700"],
                lw=0.9, linestyle=(0, (4, 2)))
        ax.text(n - 0.45, bench, d.get("benchmark_label", ""), va="center",
                ha="left", fontsize=th["font_note"], color=th["gray_700"])

    for i, (it, v) in enumerate(zip(items, vals)):
        c = color if (hi is None or i == hi) else muted
        if v is not None:
            ax.add_patch(Rectangle((i - bar_width / 2, 0), bar_width, v,
                                   facecolor=c, edgecolor="none"))
            if v >= 0:
                ax.text(i, v + 0.02 * span, f"{v:g}{unit}", ha="center",
                        va="bottom", fontsize=th["font_value"] + 1,
                        fontweight="bold", color=th["text"])
            else:
                ax.text(i, v - 0.02 * span, f"{v:g}{unit}", ha="center",
                        va="top", fontsize=th["font_value"] + 1,
                        fontweight="bold", color=th["text"])
        else:
            ax.text(i, 0.02 * span, "–", ha="center", va="bottom",
                    fontsize=th["font_value"], color=th["text_muted"])
        lab = str(it.get("label", ""))
        if it.get("sublabel"):
            lab += "\n" + str(it["sublabel"])
        ax.text(i, bot + 0.01 * span, lab, ha="center", va="top",
                fontsize=th["font_tick"], color=th["text"], linespacing=1.3)

    if d.get("legend"):
        ax.add_patch(Rectangle((0, bot - 0.10 * span), 0.14, 0.04 * span,
                               facecolor=color, edgecolor="none"))
        ax.text(0.2, bot - 0.08 * span, d["legend"], va="center",
                fontsize=th["font_note"], color=th["text_muted"])
    if source:
        fig.text(0.06, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig
