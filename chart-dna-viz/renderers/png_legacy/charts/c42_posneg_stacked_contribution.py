"""C42 — Positive/negative stacked contribution chart (State of Grocery Retail
Europe 2026, p9). Columns per category (e.g. year); each column stacks positive
contributions ABOVE a zero axis and negative contributions BELOW it. Series =
contribution components (e.g. Volume / Food inflation / Up-&downtrading). A total
label sits above each column.

Data schema:
{
  "categories": ["2020", "2021", "2022", "2023", "2024", "2025", "2025 vs 2019"],
  "series": [
    {"name": "Food inflation", "color": "#783970", "values": [8.6, 10.7, 12.8, 2.3, 2.9, 35.7, ...]},
    {"name": "Volume", "color": "#9C6C94", "values": [-2.2, -3.4, -1.6, 0.2, 0.6, -4.9, ...]},
    {"name": "Up- and downtrading", "color": "#C5A7C1", "values": [0.4, 1.3, -2.1, -0.1, -0.1, 1.7, ...]}
  ],
  "totals": [11.2, -0.5, 3.1, 8.6, 2.4, 3.4, 31.2]
}
Positive values stack upward from zero; negative values stack downward.
"""
import textwrap

from matplotlib.patches import Rectangle

from ._common import load_data, resolve_theme, new_fig, clean_ax, num, title_block

CHART_ID = "c42_posneg_stacked_contribution"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, bar_width=0.6, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "mckinsey", **theme_overrides)
    cats = d["categories"]
    series = d["series"]
    n = len(cats)
    if figsize is None:
        figsize = (max(8, 1.3 * n), 5.6)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.06, 0.14, 0.90, 0.70])
    clean_ax(ax)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    # compute positive/negative stacks per category
    pos_top = [0.0] * n
    neg_bot = [0.0] * n
    for s in series:
        for j, v in enumerate(s["values"][:n]):
            vv = num(v, 0)
            if vv >= 0:
                pos_top[j] += vv
            else:
                neg_bot[j] += vv
    totals = d.get("totals")
    ymax = max(pos_top + [num(t, 0) for t in (totals or [])] + [1]) * 1.18
    ymin = min(neg_bot + [0]) * 1.18
    ax.set_xlim(-0.6, n - 0.4)
    ax.set_ylim(ymin, ymax)
    ax.plot([-0.5, n - 0.5], [0, 0], color=th["text"], lw=1.0)

    for j in range(n):
        # positives upward
        y = 0.0
        for s in series:
            vv = num(s["values"][j], 0) if j < len(s["values"]) else 0
            if vv > 0:
                ax.add_patch(Rectangle((j - bar_width / 2, y), bar_width, vv,
                                       facecolor=s.get("color", th["purple"]),
                                       edgecolor=th["bg"], lw=0.6))
                if vv > (ymax - ymin) * 0.04:
                    ax.text(j, y + vv / 2, f"{vv:g}", ha="center", va="center",
                            fontsize=th["font_note"] - 1, color="white",
                            fontweight="bold")
                y += vv
        # negatives downward
        y = 0.0
        for s in series:
            vv = num(s["values"][j], 0) if j < len(s["values"]) else 0
            if vv < 0:
                ax.add_patch(Rectangle((j - bar_width / 2, y + vv), bar_width,
                                       -vv, facecolor=s.get("color", th["purple"]),
                                       edgecolor=th["bg"], lw=0.6))
                if -vv > (ymax - ymin) * 0.04:
                    ax.text(j, y + vv / 2, f"{vv:g}", ha="center", va="center",
                            fontsize=th["font_note"] - 1, color="white",
                            fontweight="bold")
                y += vv
        if totals and j < len(totals):
            t = num(totals[j])
            if t is not None:
                ax.text(j, max(pos_top[j], 0) + (ymax - ymin) * 0.03, f"{t:g}",
                        ha="center", va="bottom", fontsize=th["font_value"],
                        fontweight="bold", color=th["text"])
        ax.text(j, ymin - (ymax - ymin) * 0.02,
                "\n".join(textwrap.wrap(cats[j], 10)), ha="center", va="top",
                fontsize=th["font_note"], color=th["text"])
    # legend
    lx = 0.06
    for s in series:
        fig.patches.append(Rectangle((lx, 0.02), 0.012, 0.018,
                           transform=fig.transFigure,
                           facecolor=s.get("color", th["purple"]), edgecolor="none"))
        fig.text(lx + 0.016, 0.029, s["name"], va="center",
                 fontsize=th["font_note"], color=th["text"])
        lx += 0.016 + 0.006 * len(s["name"]) + 0.03
    if source:
        fig.text(0.06, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig