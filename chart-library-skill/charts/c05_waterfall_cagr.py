"""C05 — Growth-contribution waterfall with CAGR row (Exhibit 4, p12).

Floating bars accumulate contributions into a total; dashed connectors;
first bar bright green, middle bars light gray, total dark green.
A CAGR text row is printed under the category labels.

Data schema:
{
  "items": [
    {"label": "India", "value": 2.37, "cagr": 12}, ...   # contributions
  ],
  "total_label": "Total emerging markets",
  "total": 6.89,                  # optional; default = sum of items
  "total_cagr": 8,                # optional
  "cagr_header": "CAGR 2025-2030",
  "value_decimals": 2
}
Negative contributions render downward (gray with dark edge).
None/NaN values are treated as 0 and labeled '-'.
"""
from matplotlib.patches import Rectangle
from chartlib.transforms import cumulative_bounds

from ._common import (load_data, resolve_theme, new_fig, clean_ax, num,
                      fmt_pct, title_block)

CHART_ID = "c05_waterfall_cagr"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           bar_width=0.62, source=None, rotate_labels=0, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme, **theme_overrides)
    items = d["items"]
    n = len(items) + 1
    if figsize is None:
        figsize = (max(8, 0.95 * n), 5.6)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.05, 0.20, 0.92, 0.66])
    clean_ax(ax)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    vals = [num(it.get("value"), 0) for it in items]
    total = num(d.get("total"), sum(vals))
    dec = d.get("value_decimals", 2)

    cum, tops = 0.0, []
    if not vals:
        raise ValueError("items must contain at least one contribution")
    starts, ends = cumulative_bounds(vals)
    running = [0.0] + ends
    ymax = max([0, total] + running) * 1.15 or 1
    ymin = min([0, total] + running)
    ax.set_xlim(-2.0, n - 0.4)
    ax.set_ylim(min(ymin * 1.1, -0.05 * ymax), ymax)

    for i, v in enumerate(vals):
        base = cum if v >= 0 else cum + v
        color = th["green_bright"] if i == 0 else th["gray_200"]
        edge = th["gray_500"] if v < 0 else "none"
        ax.add_patch(Rectangle((i - bar_width / 2, base), bar_width,
                               abs(v) if v != 0 else 0.0001,
                               facecolor=color, edgecolor=edge, lw=0.8))
        top = cum + v
        ax.text(i, max(cum, top) + 0.025 * ymax,
                f"{v:.{dec}f}" if num(items[i].get("value")) is not None else "–",
                ha="center", va="bottom", fontsize=th["font_value"],
                fontweight=th["value_weight"], color=th["text"])
        tops.append(top)
        cum = top
    # total bar
    ax.add_patch(Rectangle((n - 1 - bar_width / 2, 0), bar_width, total,
                           facecolor=th["green_dark"], edgecolor="none"))
    ax.text(n - 1, total + 0.025 * ymax, f"{total:.{dec}f}", ha="center",
            va="bottom", fontsize=th["font_value"] + 1, fontweight="bold",
            color=th["green_dark"])
    # connectors
    prev = vals[0]
    for i in range(1, n - 1):
        ax.plot([i - 1 + bar_width / 2, i - bar_width / 2], [prev, prev],
                linestyle=th["connector_style"], color=th["connector_color"],
                lw=th["connector_width"])
        prev += vals[i]
    ax.plot([n - 2 + bar_width / 2, n - 1 - bar_width / 2], [prev, prev],
            linestyle=th["connector_style"], color=th["connector_color"],
            lw=th["connector_width"])

    # labels + CAGR row
    labels = [it.get("label", "") for it in items] + [d.get("total_label", "Total")]
    cagrs = [fmt_pct(it.get("cagr")) for it in items] + \
            [fmt_pct(d.get("total_cagr")) if d.get("total_cagr") is not None else ""]
    for i, (lab, cg) in enumerate(zip(labels, cagrs)):
        ax.text(i, -0.045 * ymax, lab.replace(" ", "\n") if rotate_labels == 90
                else "\n".join(lab.split(" ")) if len(lab) > 10 else lab,
                ha="center", va="top", fontsize=th["font_tick"],
                color=th["text"], rotation=0)
        ax.text(i, -0.20 * ymax, cg, ha="center", va="top",
                fontsize=th["font_tick"], fontweight="bold",
                color=th["green_dark"])
    ax.text(-0.75, -0.20 * ymax, d.get("cagr_header", "CAGR"), ha="right",
            va="top", fontsize=th["font_note"], color=th["text_muted"])

    if source:
        fig.text(0.05, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig
