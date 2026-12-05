"""C19 — Grouped range bars, light (AI in CPG & Retail, Exhibit 3).

Horizontal min-max range bars grouped by section, with a total row and
optional text-only rows ("Too early to tell"). Light theme.

Data schema:
{
  "groups": [
    {"name": "CPG",
     "items": [{"label": "Idea to market", "min": 50, "max": 90},
               {"label": "GEO & Agentic commerce", "text": "Too early to tell"}],
     "total": {"label": "Total prize at scale today", "min": 220, "max": 350}},
    ...
  ],
  "unit": "bps",
  "color": "#06E1AC"
}
"""
from matplotlib.patches import Rectangle

from ._common import load_data, resolve_theme, new_fig, clean_ax, num, title_block

CHART_ID = "c19_grouped_range_bars"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, row_height=0.4, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_cgf", **theme_overrides)
    groups = d["groups"]
    unit = d.get("unit", "")
    color = d.get("color") or th["mint"]
    rows = []
    for g in groups:
        rows.append(("header", g["name"]))
        for it in g["items"]:
            rows.append(("item", it))
        if g.get("total"):
            rows.append(("total", g["total"]))
    n = len(rows)
    if figsize is None:
        figsize = (9.5, 1.4 + row_height * n)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.04, 0.06, 0.92, 0.80])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.5, n - 0.2)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    allmax = max([num(it.get("max"), 0) for _, it in rows
                  if isinstance(it, dict)] + [1])
    x0, x1 = 0.30, 0.86
    scale = (x1 - x0) / allmax
    bh = 0.26
    for i, (kind, it) in enumerate(rows):
        y = n - 1 - i
        if kind == "header":
            ax.text(0.0, y, it, va="center", fontsize=th["font_label"] + 1,
                    fontweight="bold", color=th["ink"])
            continue
        label = it.get("label", "")
        weight = "bold" if kind == "total" else "normal"
        ax.text(0.0, y, label, va="center", fontsize=th["font_label"],
                fontweight=weight, color=th["text"])
        lo, hi = num(it.get("min")), num(it.get("max"))
        if it.get("text"):
            ax.text(x0, y, it["text"], va="center", fontsize=th["font_tick"],
                    color=th["text_muted"], style="italic")
        elif lo is not None and hi is not None:
            ax.add_patch(Rectangle((x0 + lo * scale, y - bh / 2),
                                   max((hi - lo) * scale, 0.004), bh,
                                   facecolor=color, edgecolor="none"))
            txt = f"{lo:g} – {hi:g} {unit}".strip()
            if kind == "total":
                txt = f"+{lo:g} – {hi:g} {unit}".strip()
            ax.text(x0 + hi * scale + 0.012, y, txt, va="center",
                    fontsize=th["font_tick"], fontweight=weight,
                    color=th["text"])
    if source:
        fig.text(0.04, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig