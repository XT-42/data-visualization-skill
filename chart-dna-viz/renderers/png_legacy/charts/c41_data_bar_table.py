"""C41 — Multi-metric data-bar table (State of the Consumer 2026, Ex6).

A matrix table where each cell holds a value plus an embedded horizontal data
bar (length proportional to value / global max). Rows = entities (e.g. countries),
columns = metrics (e.g. categories). "n/a" cells render blank.

Data schema:
{
  "row_labels": ["Brazil", "China", ...],
  "col_labels": ["Artificial flavors", "Artificial sweetener", ...],
  "matrix": [[60, 55, ...], ...],   # numbers or "n/a" / null
  "bar_color": "#0D2156",
  "max": null,                       # default = global max
  "show_value": true
}
"""
import textwrap

from matplotlib.patches import Rectangle

from ._common import load_data, resolve_theme, new_fig, clean_ax, num, title_block

CHART_ID = "c41_data_bar_table"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "mckinsey", **theme_overrides)
    rows = d["row_labels"]
    cols = d["col_labels"]
    mat = d["matrix"]
    nr, nc = len(rows), len(cols)
    bar_color = d.get("bar_color") or th["navy"]
    show_value = d.get("show_value", True)
    allv = [num(v) for row in mat for v in row if num(v) is not None]
    vmax = d.get("max") or max(allv + [1])
    if figsize is None:
        figsize = (2.6 + 1.5 * nc, 1.7 + 0.46 * nr)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.02, 0.06, 0.96, 0.80])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    label_w = 0.16
    top = 0.88
    cw = (1 - label_w) / nc
    rh = top / nr
    for j, cl in enumerate(cols):
        xc = label_w + (j + 0.5) * cw
        ax.text(xc, top + 0.02, "\n".join(textwrap.wrap(cl, 12)), ha="center",
                va="bottom", fontsize=th["font_note"], fontweight="bold",
                color=th["text"])
    for i, rl in enumerate(rows):
        yc = top - (i + 0.5) * rh
        ax.text(0.0, yc, rl, va="center", fontsize=th["font_note"],
                color=th["text"])
        if i % 2 == 0:
            ax.add_patch(Rectangle((label_w, yc - rh / 2), 1 - label_w, rh,
                                   facecolor=th["gray_d"], edgecolor="none", zorder=0))
        for j in range(nc):
            x0 = label_w + j * cw
            v = num(mat[i][j]) if i < len(mat) and j < len(mat[i]) else None
            raw = mat[i][j] if i < len(mat) and j < len(mat[i]) else None
            if v is None:
                if isinstance(raw, str):
                    ax.text(x0 + cw / 2, yc, raw, ha="center", va="center",
                            fontsize=th["font_note"] - 1, color=th["text_muted"])
                continue
            pad = 0.06 * cw
            bw = (cw * 0.66) * v / vmax
            ax.add_patch(Rectangle((x0 + pad, yc - rh * 0.22), bw, rh * 0.44,
                                   facecolor=bar_color, edgecolor="none", zorder=2))
            if show_value:
                ax.text(x0 + cw - pad, yc, f"{v:g}", ha="right", va="center",
                        fontsize=th["font_note"] - 0.5, fontweight="bold",
                        color=th["text"], zorder=3,
                        bbox=dict(boxstyle="square,pad=0.1", fc=th["bg"], ec="none"))
        ax.plot([label_w, 1], [top - (i + 1) * rh, top - (i + 1) * rh],
                color=th["gray_b"], lw=0.4)
    if source:
        fig.text(0.02, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig