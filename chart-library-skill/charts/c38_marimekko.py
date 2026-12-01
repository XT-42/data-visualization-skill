"""C38 — Marimekko / variable-width stacked columns (Global Trade 2026, Ex22).

Column WIDTH is proportional to a total (e.g. total trade $B); each column is
stacked with segments proportional to shares (e.g. trade by partner). Supports
multiple panels (e.g. Exports / Imports). Growth % above each column, total
badge below.

Data schema:
{
  "panels": [
    {"name": "Exports",
     "columns": [
       {"label": "Singapore", "total": 549, "growth": 13,
        "segments": [{"label": "United States", "value": 21, "color": "#061F79"},
                     {"label": "China (mainland)", "value": 31, "color": "#9C217D"}, ...]},
       ...]},
    ...
  ],
  "width_by": "total",
  "segment_order": ["United States", "China (mainland)", "ASEAN", "Rest of Asia-Pacific", "Rest of world"]
}
Segment values normalized to 100 within each column. Column width ∝ total.
"""
import textwrap
from chartlib.transforms import normalize_percent

from matplotlib.patches import Rectangle, FancyBboxPatch

from ._common import load_data, resolve_theme, new_fig, clean_ax, num, title_block

CHART_ID = "c38_marimekko"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, panel_gap=0.06, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "mckinsey", **theme_overrides)
    panels = d["panels"]
    np_ = len(panels)
    if figsize is None:
        figsize = (12.5, 3.0 + 2.6 * np_)
    fig = new_fig(*figsize, theme=th)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    ph = 0.80 / np_
    for pi, panel in enumerate(panels):
        ax = fig.add_axes([0.05, 0.06 + (np_ - 1 - pi) * ph, 0.90, ph * 0.90])
        clean_ax(ax)
        cols = panel["columns"]
        totals = [max(num(c.get("total"), 0), 0.001) for c in cols]
        tsum = sum(totals)
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.text(0.0, 0.98, panel.get("name", ""), fontsize=th["font_label"],
                fontweight="bold", color=th["text"], va="top")
        # width allocation with small gaps
        gap = 0.008
        avail = 1 - gap * (len(cols) - 1)
        x = 0.0
        bar_bot, bar_top = 0.22, 0.80
        for c, tot in zip(cols, totals):
            w = avail * tot / tsum
            segs = c["segments"]
            sv = normalize_percent([s.get("value") for s in segs])
            st = 100
            y = bar_bot
            for s, v in zip(segs, sv):
                h = (bar_top - bar_bot) * v / st
                col = s.get("color", th["blue"])
                ax.add_patch(Rectangle((x, y), w, h, facecolor=col,
                                       edgecolor=th["bg"], lw=0.6))
                if h > 0.05 and w > 0.03:
                    ax.text(x + w / 2, y + h / 2, f"{round(v / st * 100)}%", ha="center",
                            va="center", fontsize=th["font_note"] - 1,
                            color="white", fontweight="bold")
                y += h
            # growth above
            g = num(c.get("growth"))
            if g is not None:
                ax.text(x + w / 2, bar_top + 0.02, f"{g:+g}%", ha="center",
                        va="bottom", fontsize=th["font_note"],
                        fontweight="bold", color=th["text"])
            # label + total below
            ax.text(x + w / 2, bar_bot - 0.03,
                    "\n".join(textwrap.wrap(c.get("label", ""), 10)),
                    ha="center", va="top", fontsize=th["font_note"] - 0.5,
                    color=th["text"])
            ax.text(x + w / 2, 0.02, f"{tot:g}", ha="center", va="bottom",
                    fontsize=th["font_note"] - 0.5, color=th["text_muted"])
            x += w + gap
    # shared legend
    order = d.get("segment_order")
    if order:
        cmap = {}
        for p in panels:
            for c in p["columns"]:
                for s in c["segments"]:
                    cmap[s["label"]] = s.get("color", th["blue"])
        lx = 0.05
        for lab in order:
            fig.patches.append(Rectangle((lx, 0.015), 0.012, 0.018,
                               transform=fig.transFigure,
                               facecolor=cmap.get(lab, th["blue"]), edgecolor="none"))
            fig.text(lx + 0.016, 0.024, lab, va="center",
                     fontsize=th["font_note"] - 0.5, color=th["text"])
            lx += 0.016 + 0.006 * len(lab) + 0.03
    if source:
        fig.text(0.05, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig
