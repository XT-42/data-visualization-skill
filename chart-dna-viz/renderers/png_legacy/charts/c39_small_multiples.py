"""C39 — Small-multiples grid (State of Fashion 2026, p130).

A row (or grid) of independent mini panels sharing the x categories. Each panel
draws bars (e.g. an index) plus optional bubble markers (e.g. share of value
creators) and change-rate labels. Bubbles above a threshold are green, otherwise
gray with an X.

Data schema:
{
  "panels": [
    {"title": "Luxury", "categories": ["2023", "2024", "2025E"],
     "bars": [102, 65, 59], "bubbles": [59, 46, 42],
     "changes": ["-36%", "-9%"]},
    ...
  ],
  "columns": 3,
  "bubble_threshold": 50,
  "bar_color": "#0A466C",
  "y_label": "Index (2010 = 100)"
}
"""
import math

from matplotlib.patches import Circle, Rectangle

from ._common import load_data, resolve_theme, new_fig, num, title_block

CHART_ID = "c39_small_multiples"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "mckinsey", **theme_overrides)
    panels = d["panels"]
    ncol = d.get("columns", min(len(panels), 3))
    nrow = math.ceil(len(panels) / ncol)
    thr = d.get("bubble_threshold", 50)
    bar_color = d.get("bar_color") or th["deepblue"]
    if figsize is None:
        figsize = (3.4 * ncol, 1.6 + 2.7 * nrow)
    fig = new_fig(*figsize, theme=th)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    allbars = [num(v) for p in panels for v in p.get("bars", []) if num(v) is not None]
    vmax = max(allbars + [1]) * 1.25
    pw, ph = 0.90 / ncol, 0.78 / nrow
    for pi, p in enumerate(panels):
        cx, cy = pi % ncol, pi // ncol
        ax = fig.add_axes([0.06 + cx * pw, 0.08 + (nrow - 1 - cy) * ph,
                           pw - 0.04, ph - 0.06])
        cats = p.get("categories", [])
        bars = p.get("bars", [])
        n = len(cats)
        ax.set_xlim(-0.6, n - 0.4)
        ax.set_ylim(0, vmax)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        for s in ("left", "bottom"):
            ax.spines[s].set_color(th["gray_b"])
        ax.tick_params(labelsize=th["font_note"] - 1, colors=th["text_muted"])
        ax.set_xticks(range(n))
        ax.set_xticklabels(cats, fontsize=th["font_note"] - 1)
        ax.set_yticks([])
        ax.set_title(p.get("title", ""), fontsize=th["font_label"],
                     fontweight="bold", color=th["text"], loc="left")
        bw = 0.5
        for j, v in enumerate(bars):
            vv = num(v, 0)
            ax.add_patch(Rectangle((j - bw / 2, 0), bw, vv, facecolor=bar_color,
                                   edgecolor="none"))
            ax.text(j, vv + vmax * 0.02, f"{vv:g}", ha="center", va="bottom",
                    fontsize=th["font_note"] - 1, color=th["text"])
        bubbles = p.get("bubbles", [])
        for j, b in enumerate(bubbles):
            bb = num(b)
            if bb is None:
                continue
            by = vmax * 0.92
            ok = bb >= thr
            col = th["green"] if ok else th["gray_a"]
            ax.add_patch(Circle((j, by), vmax * 0.06, facecolor=col, edgecolor="none"))
            ax.text(j, by, f"{bb:g}", ha="center", va="center",
                    fontsize=th["font_note"] - 1.5, fontweight="bold",
                    color="white" if ok else th["text"])
            if not ok:
                ax.text(j, by - vmax * 0.10, "x", ha="center", va="center",
                        fontsize=th["font_note"] - 1, color=th["text_muted"])
        changes = p.get("changes", [])
        for j, ch in enumerate(changes):
            ax.text(j + 0.5, vmax * 0.5, ch, ha="center", va="center",
                    fontsize=th["font_note"] - 1, fontweight="bold",
                    color=th["red"] if str(ch).startswith("-") else th["green"])
    if source:
        fig.text(0.06, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig