"""C32 — Donut gauge matrix (Global Consumer Radar p8).

Grid of donut gauges: rows = stages, columns = categories. Each cell shows a
ring (green arc + tan track) with the percentage in the center. Row labels on
the left; a LESS -> MORE ACTION arrow along the bottom.

Data schema:
{
  "row_labels": ["Concerned about sustainability", "Adopting behaviors",
                 "Acting by purchasing", "Paying stated premium"],
  "col_labels": ["Nonalcoholic beverages", "Home appliances", ...],
  "values": [[54,63,...], [42,42,...], ...],   # rows x cols, 0-100
  "color": "#21BF61", "track": "#E7E1DA",
  "action_labels": ["LESS ACTION", "MORE ACTION"]
}
"""
import textwrap

from matplotlib.patches import Wedge

from ._common import load_data, resolve_theme, new_fig, clean_ax, num, title_block

CHART_ID = "c32_donut_matrix"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_consumer", **theme_overrides)
    rlabels = d["row_labels"]
    clabels = d["col_labels"]
    vals = d["values"]
    nr, nc = len(rlabels), len(clabels)
    color = d.get("color") or th["green_bright"]
    track = d.get("track") or th["warm_gray2"]
    if figsize is None:
        figsize = (3.0 + 1.25 * nc, 1.8 + 1.15 * nr)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.02, 0.08, 0.96, 0.80])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    label_w = 0.16
    top = 0.86
    cw = (1 - label_w) / nc
    rh = top / nr
    # column headers
    for j, cl in enumerate(clabels):
        xc = label_w + (j + 0.5) * cw
        ax.text(xc, top + 0.02, "\n".join(textwrap.wrap(cl, 14)), ha="center",
                va="bottom", fontsize=th["font_note"] - 1, color=th["text"],
                linespacing=1.15)
    # round donuts via ellipse transform (axes is wide, not equal-aspect)
    from matplotlib.patches import Ellipse
    from matplotlib.transforms import Affine2D
    W_in, H_in = 0.96 * figsize[0], 0.80 * figsize[1]
    cell_w_in, cell_h_in = cw * W_in, rh * H_in
    r_in = min(cell_w_in, cell_h_in) * 0.36
    rx, ry = r_in / W_in, r_in / H_in
    k = rx / ry
    for i, rl in enumerate(rlabels):
        yc = top - (i + 0.5) * rh
        ax.text(0.0, yc, "\n".join(textwrap.wrap(rl, 16)), va="center",
                fontsize=th["font_tick"], fontweight="bold", color=th["text"])
        for j in range(nc):
            xc = label_w + (j + 0.5) * cw
            raw = num(vals[i][j])
            v = min(max(raw, 0), 100) if raw is not None else 0
            tr = Affine2D().translate(-xc, -yc).scale(k, 1).translate(xc, yc) + ax.transData
            ax.add_patch(Ellipse((xc, yc), 2 * rx, 2 * ry, facecolor=track,
                                 edgecolor="none"))
            if v > 0:
                ax.add_patch(Wedge((xc, yc), ry, 90 - 3.6 * v, 90,
                                   width=ry * 0.42, facecolor=color,
                                   edgecolor="none", transform=tr))
            ax.add_patch(Ellipse((xc, yc), 2 * rx * 0.58, 2 * ry * 0.58,
                                 facecolor=th["bg"], edgecolor="none"))
            ax.text(xc, yc, f"{v:g}" if raw is not None else "–", ha="center", va="center",
                    fontsize=th["font_note"], fontweight="bold", color=th["text"])
        if i < nr - 1:
            ax.plot([label_w, 1], [top - (i + 1) * rh, top - (i + 1) * rh],
                    color=th["tan"], lw=0.5)
    al = d.get("action_labels", ["LESS ACTION", "MORE ACTION"])
    ax.annotate("", xy=(0.98, -0.06), xytext=(label_w, -0.06),
                arrowprops=dict(arrowstyle="-|>", color=th["tan"], lw=1.2))
    ax.text(label_w, -0.10, al[0], fontsize=th["font_note"], color=th["tan_deep"])
    ax.text(0.98, -0.10, al[1], ha="right", fontsize=th["font_note"],
            color=th["tan_deep"])
    if source:
        fig.text(0.02, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig
