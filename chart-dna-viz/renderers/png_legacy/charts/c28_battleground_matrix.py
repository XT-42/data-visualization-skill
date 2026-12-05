"""C28 — Battleground stat matrix (Global Payments Report 2026, Exhibit 5).

Rows = battlegrounds, each with a big percentage stat plus two text columns
(why it matters now / what providers must prove). Pale-green row bands.

Data schema:
{
  "columns": ["BATTLEGROUND", "WHY IT MATTERS NOW", "WHAT PROVIDERS HAVE TO PROVE"],
  "rows": [
    {"name": "Core performance", "stat": "~44%",
     "why": "...", "prove": "..."}, ...
  ]
}
"""
import textwrap

from matplotlib.patches import Rectangle

from ._common import load_data, resolve_theme, new_fig, clean_ax, title_block

CHART_ID = "c28_battleground_matrix"


def render(data, theme=None, figsize=(12, 5.0), title=None, subtitle=None,
           source=None, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_payments", **theme_overrides)
    rows = d["rows"]
    cols = d.get("columns", ["BATTLEGROUND", "WHY IT MATTERS NOW",
                             "WHAT PROVIDERS HAVE TO PROVE"])
    n = len(rows)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.03, 0.06, 0.94, 0.80])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    x_name, x_why, x_prove = 0.0, 0.30, 0.65
    head_h = 0.10
    for x, lab in ((x_name, cols[0]), (x_why, cols[1]), (x_prove, cols[2])):
        ax.text(x + 0.01, 1 - head_h / 2, lab, va="center",
                fontsize=th["font_note"], fontweight="bold",
                color=th["text_muted"])
    rh = (1 - head_h) / n
    for i, r in enumerate(rows):
        y1 = 1 - head_h - i * rh
        y0 = y1 - rh
        bg = th["pale_3"] if i % 2 == 0 else th["pale_1"]
        ax.add_patch(Rectangle((0, y0 + 0.006), 1, rh - 0.012, facecolor=bg,
                               edgecolor="none"))
        yc = (y0 + y1) / 2
        ax.text(x_name + 0.015, yc + rh * 0.18, r["name"], va="center",
                fontsize=th["font_label"] + 1, fontweight="bold",
                color=th["pay_ink"])
        ax.text(x_name + 0.015, yc - rh * 0.16, r.get("stat", ""), va="center",
                fontsize=th["font_title"] + 4, fontweight="bold",
                color=th["green_bright"])
        ax.text(x_why + 0.01, yc, "\n".join(textwrap.wrap(r.get("why", ""), 34)),
                va="center", fontsize=th["font_tick"], color=th["text"],
                linespacing=1.3)
        ax.text(x_prove + 0.01, yc, "\n".join(textwrap.wrap(r.get("prove", ""), 34)),
                va="center", fontsize=th["font_tick"], color=th["text"],
                linespacing=1.3)
    if source:
        fig.text(0.03, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig