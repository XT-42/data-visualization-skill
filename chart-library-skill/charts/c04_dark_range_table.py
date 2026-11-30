"""C04 — Dark range-bar table (unnumbered sidebar exhibit, p8).

Dark-background hybrid table: each row shows a market, an AUM range bar
(min..max), plus CAGR / firms / definition text columns.

Data schema:
{
  "rows": [
    {"market": "US", "aum_min": 3500, "aum_max": 4000,
     "cagr": "10%", "firms": "8K-10K", "definition": "..."}, ...
  ],
  "headers": {"market": "MARKET", "aum": "AUM ($BILLIONS, RANGE)",
              "cagr": "ESTIMATED CAGR", "firms": "FIRMS",
              "definition": "DEFINITION"}
}
aum values numeric; cagr/firms/definition are display strings.
Rows with missing aum values render text-only. Uses bcg_dark theme by default.
"""
from matplotlib.patches import Rectangle

from ._common import load_data, resolve_theme, new_fig, clean_ax, num, wrap

CHART_ID = "c04_dark_range_table"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           row_height=0.52, source=None, definition_width=34,
           **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_dark", **theme_overrides)
    rows = d["rows"]
    n = len(rows)
    headers = d.get("headers", {})
    if figsize is None:
        figsize = (11.5, 1.5 + row_height * n)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.04, 0.05, 0.92, 0.82])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.6, n + 0.4)

    if title:
        fig.text(0.04, 0.975, title, fontsize=th["font_title"],
                 fontweight="bold", va="top", color=th["text"])
    if subtitle:
        fig.text(0.04, 0.925, subtitle, fontsize=th["font_subtitle"],
                 va="top", color=th["green_bright"])

    # column x anchors
    x_market, x_bar0, x_bar1 = 0.005, 0.14, 0.40
    x_cagr, x_firms, x_def = 0.55, 0.66, 0.72
    hy = n + 0.05
    for x, key, default, ha in (
            (x_market, "market", "MARKET", "left"),
            (x_bar0, "aum", "AUM (RANGE)", "left"),
            (x_cagr, "cagr", "CAGR", "center"),
            (x_firms, "firms", "FIRMS", "center"),
            (x_def, "definition", "DEFINITION", "left")):
        ax.text(x, hy, headers.get(key, default), fontsize=th["font_note"],
                color=th["green_bright"], fontweight="bold", va="bottom", ha=ha)

    amax = max((num(r.get("aum_max"), 0) for r in rows), default=1) or 1
    scale = (x_bar1 - x_bar0) / amax
    bh = 0.26
    for i, r in enumerate(rows):
        y = n - 1 - i
        ax.text(x_market, y, r.get("market", ""), va="center",
                fontsize=th["font_label"], fontweight="bold", color=th["text"])
        lo, hi = num(r.get("aum_min")), num(r.get("aum_max"))
        if lo is not None and hi is not None and hi >= lo:
            # common-origin bar (length ~ max) with bright range cap min..max
            ax.add_patch(Rectangle((x_bar0, y - bh / 2),
                                   max(hi * scale, 0.004), bh,
                                   facecolor=th["green_dark"],
                                   edgecolor="none"))
            ax.add_patch(Rectangle((x_bar0 + lo * scale, y - bh / 2),
                                   max((hi - lo) * scale, 0.004), bh,
                                   facecolor=th["green_bright"],
                                   edgecolor="none"))
            ax.text(x_bar1 + 0.012, y, r.get("aum_text", f"{lo:g}–{hi:g}"),
                    va="center", fontsize=th["font_tick"], color=th["text"])
        ax.text(x_cagr, y, str(r.get("cagr", "–")), va="center", ha="center",
                fontsize=th["font_value"], fontweight="bold",
                color=th["green_bright"])
        ax.text(x_firms, y, str(r.get("firms", "–")), va="center", ha="center",
                fontsize=th["font_tick"], color=th["text"])
        ax.text(x_def, y, wrap(r.get("definition", ""), definition_width),
                va="center", fontsize=th["font_note"], color=th["text_muted"])
        if i < n - 1:
            ax.plot([0, 1], [y - 0.5, y - 0.5], color=th["grid"], lw=0.5)

    if source:
        fig.text(0.04, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig