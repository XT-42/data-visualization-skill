"""C31 — Binary category heatmap (Global Consumer Radar p5).

Rows = categories, columns = markets (grouped, e.g. developed / developing).
Each cell is binary: net increase (pale green) or net decrease (warm gray).
No cell numbers; group brackets under the columns.

Data schema:
{
  "row_labels": ["House or apartment rental", ...],
  "cols": [{"label": "France", "group": "Developed countries"}, ...],
  "matrix": [[1,1,...], ...],     # 1 = increase, 0 = decrease
  "increase_color": "#A8F0B8", "decrease_color": "#DFD7CD",
  "increase_label": "Categories with net increase in spending",
  "decrease_label": "Categories with net decrease in spending"
}
"""
from matplotlib.patches import Rectangle

from ._common import load_data, resolve_theme, new_fig, clean_ax, title_block

CHART_ID = "c31_category_heatmap"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, cell_pad=0.06, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_consumer", **theme_overrides)
    rows = d["row_labels"]
    cols = d["cols"]
    mat = d["matrix"]
    nr, nc = len(rows), len(cols)
    ic = d.get("increase_color") or th["pale_green"]
    dc = d.get("decrease_color") or th["warm_gray3"]
    if figsize is None:
        figsize = (3.4 + 0.95 * nc, 1.8 + 0.34 * nr)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.02, 0.10, 0.96, 0.78])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    label_w = 0.26
    top = 0.90
    cw = (1 - label_w) / nc
    rh = top / nr
    # column headers
    for j, c in enumerate(cols):
        xc = label_w + (j + 0.5) * cw
        ax.text(xc, top + 0.02, c["label"], ha="center", va="bottom",
                fontsize=th["font_tick"], fontweight="bold", color=th["text"],
                rotation=0)
    # cells
    for i, rl in enumerate(rows):
        yc = top - (i + 0.5) * rh
        ax.text(0.0, yc, rl, va="center", fontsize=th["font_tick"],
                color=th["text"])
        for j in range(nc):
            x0 = label_w + j * cw
            val = mat[i][j] if i < len(mat) and j < len(mat[i]) else 0
            col = ic if val else dc
            ax.add_patch(Rectangle((x0 + cell_pad * cw, yc - rh / 2 + cell_pad * rh),
                                   cw * (1 - 2 * cell_pad), rh * (1 - 2 * cell_pad),
                                   facecolor=col, edgecolor=th["tan"], lw=0.5))
    # group brackets
    groups = []
    for j, c in enumerate(cols):
        g = c.get("group", "")
        if groups and groups[-1][0] == g:
            groups[-1][2] = j
        else:
            groups.append([g, j, j])
    for g, j0, j1 in groups:
        x0 = label_w + j0 * cw
        x1 = label_w + (j1 + 1) * cw
        ax.plot([x0 + 0.005, x1 - 0.005], [-0.02, -0.02], color=th["tan"], lw=1.0)
        ax.text((x0 + x1) / 2, -0.05, g, ha="center", va="top",
                fontsize=th["font_note"], color=th["tan_deep"])
    # legend
    ax.add_patch(Rectangle((label_w, -0.12), 0.02, 0.025, facecolor=ic, edgecolor="none"))
    ax.text(label_w + 0.025, -0.108, d.get("increase_label", "Net increase"),
            va="center", fontsize=th["font_note"], color=th["text"])
    ax.add_patch(Rectangle((label_w + 0.30, -0.12), 0.02, 0.025, facecolor=dc, edgecolor="none"))
    ax.text(label_w + 0.325, -0.108, d.get("decrease_label", "Net decrease"),
            va="center", fontsize=th["font_note"], color=th["text"])
    if source:
        fig.text(0.02, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig