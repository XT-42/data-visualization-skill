"""C36 — Adoption-stage distribution comparison (AI Value Gap, Exhibit 8).

Area/line distribution across adoption stages (Not adopted -> Planned -> Pilot
-> Scaling -> Fully deployed) for two cohorts (future-built green vs laggards
tan), with deployed-total annotations and an optional side note.

Data schema:
{
  "stages": ["Not adopted", "Planned", "Pilot", "Scaling", "Fully deployed"],
  "series": [
    {"name": "Future-built", "values": [3, 8, 27, 42, 20],
     "color": "#21BF61", "deployed_total": "62%"},
    {"name": "Laggards", "values": [23, 34, 31, 11, 1],
     "color": "#C4B5A4", "deployed_total": "12%"}
  ],
  "annotation": "Months to fully deploy: 9-12 vs 12-18"
}
"""
import textwrap

from ._common import load_data, resolve_theme, new_fig, num, title_block

CHART_ID = "c36_stage_distribution"


def render(data, theme=None, figsize=(11, 5.4), title=None, subtitle=None,
           source=None, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_consumer", **theme_overrides)
    stages = d["stages"]
    series = d["series"]
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.06, 0.16, 0.88, 0.68])
    if title or subtitle:
        title_block(fig, title, subtitle, th)
    ns = len(stages)
    allv = [num(v) for s in series for v in s["values"] if num(v) is not None]
    vmax = max(allv + [1])
    ax.set_xlim(-0.2, ns - 0.8)
    ax.set_ylim(0, vmax * 1.25)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax.spines[sp].set_color(th["tan"])
    ax.tick_params(labelsize=th["font_tick"], colors=th["text_muted"])
    ax.set_xticks(range(ns))
    ax.set_xticklabels([textwrap.fill(s, 10) for s in stages],
                       fontsize=th["font_tick"])
    ax.grid(axis="y", color=th["warm_gray2"], lw=0.6)
    ax.set_axisbelow(True)

    for si, s in enumerate(series):
        col = s.get("color", th["green_bright"])
        xs = list(range(len(s["values"])))
        ys = [num(v, float('nan')) for v in s["values"]]
        ax.fill_between(xs, ys, color=col, alpha=0.30)
        ax.plot(xs, ys, color=col, lw=2.2, marker="o", markersize=5,
                label=s["name"])
        for x, y in zip(xs, ys):
            if y != y:
                continue
            ax.text(x, y + vmax * 0.03, f"{y:g}", ha="center",
                    fontsize=th["font_note"], fontweight="bold", color=col)
        if s.get("deployed_total"):
            ax.text(0.98, 0.98 - si * 0.08, f'Deployed: {s["deployed_total"]}', transform=ax.transAxes,
                    ha="right", fontsize=th["font_label"], fontweight="bold",
                    color=col)
    ax.legend(loc="upper left", frameon=False, fontsize=th["font_tick"])
    if d.get("annotation"):
        fig.text(0.06, 0.04, d["annotation"], fontsize=th["font_note"],
                 color=th["text_muted"])
    if source:
        fig.text(0.06, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig
