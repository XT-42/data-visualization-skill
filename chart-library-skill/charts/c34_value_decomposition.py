"""C34 — Value decomposition, core vs support (AI Value Gap, Exhibit 3).

A horizontal 100% decomposition split into groups (e.g. Core business green
ramp / Support functions tan). Each function segment is labeled with its %;
group total badges (70% / 30%) and change-vs-prior badges (+8 pp / -8 pp).

Data schema:
{
  "groups": [
    {"name": "Core business", "total": 70, "color": "#197A56",
     "segments": [{"label": "R&D and innovation", "value": 15}, ...]},
    {"name": "Support functions", "total": 30, "color": "#C4B5A4",
     "segments": [{"label": "IT", "value": 13}, ...]}
  ],
  "changes": [{"label": "Total core", "delta": 8}, {"label": "Total support", "delta": -8}]
}
Segment values normalized within the whole (sum ~100). Change badges: green
pill for positive, red outline for negative.
"""
import textwrap
from chartlib.transforms import normalize_percent

from matplotlib.patches import Rectangle, FancyBboxPatch

from ._common import load_data, resolve_theme, new_fig, clean_ax, num, title_block

CHART_ID = "c34_value_decomposition"


def _tc(h):
    h = h.lstrip("#")
    return "white" if sum(int(h[i:i+2], 16) for i in (0, 2, 4)) / 3 < 150 else "#1A1A1A"


def render(data, theme=None, figsize=(12, 5.6), title=None, subtitle=None,
           source=None, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_consumer", **theme_overrides)
    groups = d["groups"]
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.03, 0.30, 0.94, 0.52])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    allv = [num(s.get("value"), 0) for g in groups for s in g["segments"]]
    tot = sum(allv) or 1
    shares = iter(normalize_percent(allv))
    x = 0.0
    bar_y, bar_h = 0.45, 0.30
    for g in groups:
        gc = g.get("color", th["green_dark"])
        segs = g["segments"]
        gv = sum(num(s.get("value"), 0) for s in segs)
        # group label above
        gx0 = x
        for k, s in enumerate(segs):
            v = num(s.get("value"), 0)
            w = next(shares) / 100
            shade = gc if k % 2 == 0 else _lighten(gc, 0.18)
            ax.add_patch(Rectangle((x, bar_y), w, bar_h, facecolor=shade,
                                   edgecolor=th["bg"], lw=0.8))
            if w > 0.035:
                ax.text(x + w / 2, bar_y + bar_h / 2, f"{round(w * 100)}%",
                        ha="center", va="center", fontsize=th["font_note"],
                        fontweight="bold", color=_tc(shade))
            # segment label below, alternating heights
            ly = bar_y - 0.06 - (k % 2) * 0.16
            ax.text(x + w / 2, ly, "\n".join(textwrap.wrap(s["label"], 10)),
                    ha="center", va="top", fontsize=th["font_note"] - 0.5,
                    color=th["text"])
            x += w
        # group total badge
        ax.add_patch(FancyBboxPatch((gx0 + 0.002, bar_y + bar_h + 0.04),
                     x - gx0 - 0.004, 0.12,
                     boxstyle="round,pad=0.004,rounding_size=0.02",
                     facecolor=gc, edgecolor="none"))
        ax.text((gx0 + x) / 2, bar_y + bar_h + 0.10,
                f'{g["name"]}  {num(g.get("total"), round(gv)):g}%',
                ha="center", va="center", fontsize=th["font_label"],
                fontweight="bold", color=_tc(gc))
    # change badges
    changes = d.get("changes", [])
    if changes:
        nc = len(changes)
        cw = 1 / nc
        for j, c in enumerate(changes):
            delta = num(c.get("delta"), 0)
            pos = delta >= 0
            col = th["green_bright"] if pos else th["red"]
            cx = j * cw + cw / 2
            ax.add_patch(FancyBboxPatch((cx - 0.06, 0.02), 0.12, 0.10,
                         boxstyle="round,pad=0.004,rounding_size=0.05",
                         facecolor=col if pos else th["bg"],
                         edgecolor=col, lw=1.2))
            ax.text(cx, 0.07, f"{delta:+g} pp", ha="center", va="center",
                    fontsize=th["font_note"], fontweight="bold",
                    color="white" if pos else col)
            ax.text(cx, -0.04, c.get("label", ""), ha="center", va="top",
                    fontsize=th["font_note"] - 0.5, color=th["text_muted"])
    if source:
        fig.text(0.03, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig


def _lighten(h, f):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i+2], 16) for i in (0, 2, 4))
    r, g, b = (int(c + (255 - c) * f) for c in (r, g, b))
    return "#%02X%02X%02X" % (r, g, b)
