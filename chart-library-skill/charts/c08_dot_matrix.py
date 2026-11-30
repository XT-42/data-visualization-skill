"""C08 — Dot-size matrix table (Exhibit 7, p17).

Columns = markets (each with its own color), rows = metrics.
"dot" rows encode value by dot DIAMETER (linear, like the original:
d_pt ~= value * 1.05); "text" rows print plain bold numbers.

Data schema:
{
  "columns": [
    {"label": "Mainland China", "color": "#0E3E1B"},   # color optional
    {"label": "Singapore"}, ...
  ],
  "rows": [
    {"metric": "% of businesses under founder leadership",
     "mode": "dot", "suffix": "%", "values": [60, 47, ...]},
    {"metric": "Median age of leadership",
     "mode": "text", "suffix": "", "values": [56, 71, ...]}
  ]
}
None/NaN values render as '-'. Default column colors follow the original
left-to-right assignment: ink, dark, bright, neon, pale, gray500, gray300.
"""
import math

from matplotlib.patches import Circle

from ._common import (load_data, resolve_theme, new_fig, clean_ax, num,
                      title_block)

CHART_ID = "c08_dot_matrix"

_DEFAULT_COLORS = ["#0E3E1B", "#197A56", "#21BF61", "#7EF473", "#A8F0B8",
                   "#7A7A7A", "#B1B1B1"]


def _is_dark(hexcolor):
    h = hexcolor.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return (r + g + b) / 3 < 140


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme, **theme_overrides)
    cols = d["columns"]
    rows = d["rows"]
    nc, nr = len(cols), len(rows)
    if figsize is None:
        figsize = (2.2 + 1.05 * nc, 1.6 + 1.35 * nr)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.03, 0.06, 0.94, 0.78])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    label_w = 0.16
    cw = (1 - label_w) / nc
    head_h = 0.10
    rh = (1 - head_h) / nr
    max_dot = min(cw * 0.82, rh * 0.72)     # axes-fraction diameter cap

    # column headers
    for j, c in enumerate(cols):
        xc = label_w + (j + 0.5) * cw
        ax.text(xc, 1 - head_h / 2, c.get("label", ""), ha="center",
                va="center", fontsize=th["font_label"], fontweight="bold",
                color=th["text"])

    vmax = max((num(v, 0) for r in rows if r.get("mode", "dot") == "dot"
                for v in r["values"]), default=1) or 1
    # convert axes fraction to points for diameter check
    fx = figsize[0] * 0.94 * 72
    fy = figsize[1] * 0.78 * 72

    for i, r in enumerate(rows):
        yc = 1 - head_h - (i + 0.5) * rh
        ax.text(0.005, yc, "\n".join(_wrap_metric(r.get("metric", ""))),
                ha="left", va="center", fontsize=th["font_label"],
                color=th["text"])
        mode = r.get("mode", "dot")
        suffix = r.get("suffix", "")
        for j, v in enumerate(r["values"][:nc]):
            xc = label_w + (j + 0.5) * cw
            color = cols[j].get("color") or _DEFAULT_COLORS[j % len(_DEFAULT_COLORS)]
            val = num(v)
            if mode == "dot":
                if val is None:
                    ax.text(xc, yc, "–", ha="center", va="center",
                            fontsize=th["font_label"], color=th["text_muted"])
                    continue
                d_pt = max(val / vmax * max_dot * min(fx, fy), 3.0)
                dx, dy = d_pt / fx, d_pt / fy
                ax.add_patch(_ellipse(xc, yc, dx, dy, color))
                label = f"{val:g}{suffix}"
                if d_pt >= 14:
                    ax.text(xc, yc, label, ha="center", va="center",
                            fontsize=th["font_note"] + 0.5, fontweight="bold",
                            color="white" if _is_dark(color) else th["green_ink"])
                else:
                    ax.text(xc, yc - dy / 2 - 0.02, label, ha="center",
                            va="top", fontsize=th["font_note"],
                            color=th["text"])
            else:
                ax.text(xc, yc, f"{val:g}{suffix}" if val is not None else "–",
                        ha="center", va="center", fontsize=th["font_subtitle"],
                        fontweight="bold", color=th["text"])
        if i < nr - 1:
            yline = 1 - head_h - (i + 1) * rh
            ax.plot([0, 1], [yline, yline], color=th["gray_200"], lw=0.7)

    if source:
        fig.text(0.03, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig


def _ellipse(xc, yc, dx, dy, color):
    """Circle in display space via ellipse in axes fraction."""
    from matplotlib.patches import Ellipse
    return Ellipse((xc, yc), dx, dy, facecolor=color, edgecolor="none")


def _wrap_metric(text, width=18):
    import textwrap
    return textwrap.wrap(text, width=width)