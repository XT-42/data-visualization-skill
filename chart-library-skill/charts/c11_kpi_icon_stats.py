"""C11 — KPI icon stat cards (Retail Predictions poster, panel 01).

Big-number stat cards, each with a colored icon circle, metric label and
explanatory note. Horizontal row (or grid) of N stats.

Data schema:
{
  "stats": [
    {"value": "25%", "label": "Employee time saved on manual tasks",
     "note": "Inventory checks, price updates, basic customer questions",
     "icon_color": "#FFE68F", "icon": "clock"}, ...
  ],
  "columns": 3
}
icon: "clock" | "smile" | "cost" | any single character | None (plain circle).
Icons are simplified geometric glyphs (assumption: original line icons are
not extractable).
"""
import math
import textwrap

from matplotlib.patches import Circle, Wedge

from ._common import load_data, resolve_theme, new_fig, clean_ax, title_block

CHART_ID = "c11_kpi_icon_stats"


def _draw_icon(ax, xc, yc, r, kind, color):
    ax.add_patch(Circle((xc, yc), r, facecolor=color, edgecolor="none"))
    ic = "#0B0A08"
    if kind == "clock":
        ax.add_patch(Circle((xc, yc), r * 0.55, facecolor="none",
                            edgecolor=ic, lw=1.4))
        ax.plot([xc, xc], [yc, yc + r * 0.38], color=ic, lw=1.4)
        ax.plot([xc, xc + r * 0.28], [yc, yc], color=ic, lw=1.4)
    elif kind == "smile":
        ax.add_patch(Wedge((xc, yc - r * 0.05), r * 0.5, 200, 340,
                           width=r * 0.12, facecolor=ic, edgecolor="none"))
        ax.add_patch(Circle((xc - r * 0.25, yc + r * 0.22), r * 0.09,
                            facecolor=ic, edgecolor="none"))
        ax.add_patch(Circle((xc + r * 0.25, yc + r * 0.22), r * 0.09,
                            facecolor=ic, edgecolor="none"))
    elif kind == "cost":
        ax.text(xc, yc, "$", ha="center", va="center", fontsize=r * 260,
                fontweight="bold", color=ic)
    elif kind:
        ax.text(xc, yc, str(kind)[:1], ha="center", va="center",
                fontsize=r * 240, fontweight="bold", color=ic)


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, note_width=26, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_retail", **theme_overrides)
    stats = d["stats"]
    ncol = d.get("columns", min(len(stats), 3))
    nrow = math.ceil(len(stats) / ncol)
    if figsize is None:
        figsize = (3.4 * ncol, 1.2 + 2.5 * nrow)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.03, 0.05, 0.94, 0.80])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    cw, ch = 1 / ncol, 1 / nrow
    default_colors = [th["yellow_light"], th["coral_light"], th["green_pale"]]
    for i, s in enumerate(stats):
        cx, cy = i % ncol, i // ncol
        xc = (cx + 0.5) * cw
        ytop = 1 - cy * ch
        r = 0.055 * min(1, 3 / ncol)
        icolor = s.get("icon_color") or default_colors[i % len(default_colors)]
        _draw_icon(ax, xc, ytop - 0.10 * ch, r, s.get("icon"), icolor)
        ax.text(xc, ytop - 0.30 * ch, str(s.get("value", "")), ha="center",
                va="center", fontsize=th["font_title"] + 10, fontweight="bold",
                color=th.get("retail_dark", th["green_dark"]))
        ax.text(xc, ytop - 0.47 * ch,
                "\n".join(textwrap.wrap(s.get("label", ""), 24)),
                ha="center", va="top", fontsize=th["font_label"],
                fontweight="bold", color=th["text"])
        ax.text(xc, ytop - 0.66 * ch,
                "\n".join(textwrap.wrap(s.get("note", ""), note_width)),
                ha="center", va="top", fontsize=th["font_note"],
                color=th["text_muted"], linespacing=1.3)
    if source:
        fig.text(0.03, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig