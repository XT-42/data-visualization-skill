"""C07 — Stage x capability roadmap matrix (Exhibit 6, p14).

Chevron-headed stage columns (dark -> bright -> neon green) crossed with
capability rows; each cell holds a bullet list. Pure-text schema, fully
parameterized (any number of stages/rows).

Data schema:
{
  "stages": ["Define target clients and build the basics",
             "Expand offering and scale client base",
             "Further differentiate clients ..."],
  "rows": [
    {"capability": "Coverage model",
     "cells": [["Segment retail client base", "Select top RMs"],
               ["Attract new WM clients", "..."],
               ["...", "..."]]}, ...
  ]
}
cells[i] is the bullet list for stage i; missing/empty cells render blank.
"""
import math
import textwrap

from matplotlib.patches import Polygon, Rectangle

from ._common import load_data, resolve_theme, new_fig, clean_ax, title_block

CHART_ID = "c07_roadmap_matrix"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           wrap_width=30, source=None, column_colors=None, progress_arrow=False,
           **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme, **theme_overrides)
    stages = d["stages"]
    rows = d["rows"]
    ns, nr = len(stages), len(rows)
    if figsize is None:
        figsize = (3.4 + 3.1 * ns, 1.7 + 1.05 * nr)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.03, 0.05, 0.94, 0.80])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    label_w = 0.13
    col_w = (1 - label_w) / ns
    head_h = 0.14
    # --- chevron headers ---
    colors = column_colors or [th["green_dark"], th["green_bright"], th["green_neon"]]
    txts = ["white", "white", th["green_ink"]]
    notch = 0.018
    for j, s in enumerate(stages):
        x0 = label_w + j * col_w
        x1 = x0 + col_w - 0.006
        y0, y1 = 1 - head_h, 1.0
        ym = (y0 + y1) / 2
        pts = [(x0, y0), (x1 - notch, y0), (x1, ym), (x1 - notch, y1), (x0, y1)]
        if j > 0:
            pts.append((x0 + notch, ym))
        c = colors[j % len(colors)]
        ax.add_patch(Polygon(pts, closed=True, facecolor=c, edgecolor="none"))
        # pick readable text color from fill luminance
        hh = c.lstrip("#")
        lum = sum(int(hh[k:k+2], 16) for k in (0, 2, 4)) / 3
        tc = "white" if lum < 150 else th["green_ink"]
        ax.text((x0 + x1) / 2 + (notch / 2 if j > 0 else 0), ym,
                "\n".join(textwrap.wrap(s, width=30)), ha="center",
                va="center", fontsize=th["font_label"], fontweight="bold",
                color=tc)
    if progress_arrow:
        ax.annotate("", xy=(0.99, 1.035), xytext=(label_w, 1.035),
                    arrowprops=dict(arrowstyle="-|>", color=th["green_dark"],
                                    lw=1.5))

    # --- row heights proportional to content ---
    def cell_lines(cell):
        if not cell:
            return 1
        return sum(max(1, math.ceil(len(b) / wrap_width)) for b in cell) + \
            (len(cell) - 1) * 0.4

    line_counts = [max([cell_lines(r["cells"][j]) if j < len(r["cells"]) else 1
                        for j in range(ns)] + [2]) for r in rows]
    total = sum(line_counts)
    avail = 1 - head_h - 0.02
    y = 1 - head_h - 0.01
    for ri, r in enumerate(rows):
        rh = avail * line_counts[ri] / total
        y0 = y - rh
        # capability label block
        ax.add_patch(Rectangle((0, y0 + 0.004), label_w - 0.01, rh - 0.008,
                               facecolor=th["green_ink"], edgecolor="none"))
        ax.text((label_w - 0.01) / 2, (y0 + y) / 2,
                "\n".join(textwrap.wrap(r.get("capability", ""), width=12)),
                ha="center", va="center", fontsize=th["font_label"],
                fontweight="bold", color="white")
        for j in range(ns):
            x0 = label_w + j * col_w
            if column_colors:
                bg = colors[j % len(colors)]
                hh = bg.lstrip("#")
                lum = sum(int(hh[k:k+2], 16) for k in (0, 2, 4)) / 3
                cell_tc = "white" if lum < 150 else th["text"]
            else:
                bg = th["gray_100"] if ri % 2 == 0 else th["bg"]
                cell_tc = th["text"]
            ax.add_patch(Rectangle((x0, y0 + 0.004), col_w - 0.006, rh - 0.008,
                                   facecolor=bg, edgecolor="none"))
            cell = r["cells"][j] if j < len(r["cells"]) else []
            ty = y - 0.018
            line_h = (rh - 0.03) / max(line_counts[ri], 1)
            for b in (cell or []):
                wrapped = textwrap.wrap("· " + str(b), width=wrap_width)
                ax.text(x0 + 0.012, ty, "\n".join(wrapped), ha="left",
                        va="top", fontsize=th["font_tick"], color=cell_tc,
                        linespacing=1.25)
                ty -= line_h * (len(wrapped) + 0.4)
        y = y0
    if source:
        fig.text(0.03, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig