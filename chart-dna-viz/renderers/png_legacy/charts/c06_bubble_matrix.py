"""C06 — Growth x maturity bubble matrix (Exhibit 5, p13).

Qualitative 3x3 band matrix: x = market maturity (0-100), y = growth
potential (0-100); bubble AREA is log-scaled to absolute market size.
Band boundaries and labels are configurable; a continuous-axis mode is
available via bands=False.

Data schema:
{
  "points": [
    {"label": "India", "x": 66.6, "y": 88.9, "size": 2.37}, ...
  ],
  "x_bands": ["Low", "Medium", "High"],
  "y_bands": ["Low (0-5%)", "Medium (>5-9%)", "High (>9%)"],
  "x_bounds": [33, 66], "y_bounds": [25, 65],
  "x_title": "MARKET MATURITY",
  "y_title": "GROWTH POTENTIAL CAGR",
  "size_legend": "Absolute size of market growth, US$ (log scale)"
}
size > 0 required for log scaling; non-positive/NaN sizes get minimum radius.
"""
import math

import matplotlib.pyplot as plt

from ._common import (load_data, resolve_theme, new_fig, clean_ax, num,
                      title_block)

CHART_ID = "c06_bubble_matrix"


def render(data, theme=None, figsize=(9.5, 6.2), title=None, subtitle=None,
           bands=True, size_scale=1.0, label_size=None, source=None,
           **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme, **theme_overrides)
    pts = d["points"]
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.14, 0.13, 0.82, 0.72])
    clean_ax(ax)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    ax.set_xlim(-4, 104)
    ax.set_ylim(-4, 104)

    xb = d.get("x_bounds", [33, 66])
    yb = d.get("y_bounds", [25, 65])
    if bands:
        for x in xb:
            ax.plot([x, x], [-2, 102], color=th["gray_200"], lw=1.0)
        for y in yb:
            ax.plot([-2, 102], [y, y], color=th["gray_200"], lw=1.0)
        xlabels = d.get("x_bands", ["Low", "Medium", "High"])
        ylabels = d.get("y_bands", ["Low", "Medium", "High"])
        xcenters = [(0 + xb[0]) / 2, (xb[0] + xb[1]) / 2, (xb[1] + 100) / 2]
        ycenters = [(0 + yb[0]) / 2, (yb[0] + yb[1]) / 2, (yb[1] + 100) / 2]
        for xc, lab in zip(xcenters, xlabels):
            ax.text(xc, -6, lab, ha="center", va="top",
                    fontsize=th["font_label"], color=th["text"])
        for yc, lab in zip(ycenters, ylabels):
            ax.text(-6, yc, lab, ha="right", va="center",
                    fontsize=th["font_label"], color=th["text"])
    else:
        for s in ("bottom", "left"):
            ax.spines[s].set_visible(True)
            ax.spines[s].set_color(th["grid"])
        ax.set_xticks([0, 25, 50, 75, 100])
        ax.set_yticks([0, 25, 50, 75, 100])
        ax.tick_params(labelsize=th["font_tick"], colors=th["text_muted"])

    ax.text(50, -13, d.get("x_title", ""), ha="center", va="top",
            fontsize=th["font_note"], fontweight="bold",
            color=th["text_muted"])
    ax.text(-13.5, 50, d.get("y_title", ""), ha="center", va="center",
            rotation=90, fontsize=th["font_note"], fontweight="bold",
            color=th["text_muted"])

    # log-scaled bubble areas, calibrated to the original PDF geometry:
    # area_pt2 ~= 357*log10(size) + 618 on a 485pt-wide plot.
    plot_w_pt = figsize[0] * 0.82 * 72
    k = (plot_w_pt / 485.0) ** 2 * size_scale
    sizes, radii_pt = [], []
    for p in pts:
        v = num(p.get("size"))
        a = (357 * math.log10(v) + 618) * k if v and v > 0 else 120 * k
        a = max(a, 90 * k)
        sizes.append(a)
        radii_pt.append(math.sqrt(a / math.pi))

    xs = [num(p.get("x"), 50) for p in pts]
    ys = [num(p.get("y"), 50) for p in pts]
    ax.scatter(xs, ys, s=sizes, color=th["green_dark"], edgecolors="none",
               zorder=3)

    # labels with simple anti-overlap nudging
    fs = label_size or th["font_tick"]
    placed = []
    order = sorted(range(len(pts)), key=lambda i: (-ys[i], xs[i]))
    for i in order:
        r_data = radii_pt[i] / (plot_w_pt / 108)  # pt -> data units
        side = -1 if xs[i] > 86 else 1
        lx = xs[i] + side * (r_data + 1.2)
        ly = ys[i]
        for (px, py, pr) in placed:
            if abs(lx - px) < 14 and abs(ly - py) < 4.5:
                ly = py + 4.8
        placed.append((lx, ly, r_data))
        ax.text(lx, ly, pts[i].get("label", ""),
                ha="left" if side > 0 else "right", va="center",
                fontsize=fs, color=th["text"], zorder=4)

    if d.get("size_legend"):
        fig.text(0.55, 0.035, "●  " + d["size_legend"], ha="center",
                 fontsize=th["font_note"], color=th["text_muted"])
    if source:
        fig.text(0.055, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig