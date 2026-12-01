"""C23 — Capital flow map (Global Wealth Report 2025, Exhibit 3).

Geographically-positioned booking-center bubbles (CAGR + 5-year inflow inside)
connected by curved flow arcs with value labels; source-region labels around.

ASSUMPTION: the original world-map silhouette is replaced by a plain light
band; node coordinates are parameterized (x, y in 0-100).

Data schema:
{
  "nodes": [{"label": "US", "x": 22, "y": 60, "cagr": 4.2, "inflow": 331}, ...],
  "flows": [{"from": [10, 40], "to": "US", "value": 119}, ...],
  "sources": [{"label": "Western Europe", "x": 48, "y": 72}, ...],
  "inflow_unit": "bn"
}
`from` may be a node label or an [x, y] point.
"""
import math

from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

from ._common import (load_data, resolve_theme, new_fig, clean_ax, num,
                      title_block)

CHART_ID = "c23_flow_map"


def render(data, theme=None, figsize=(11.5, 6.5), title=None, subtitle=None,
           source=None, node_radius=4.2, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_green", **theme_overrides)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.03, 0.06, 0.94, 0.80])
    clean_ax(ax)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.set_aspect("equal")
    if title or subtitle:
        title_block(fig, title, subtitle, th)
    ax.add_patch(Rectangle((0, 0), 100, 100, facecolor=th["gray_100"],
                           edgecolor="none", zorder=0))

    nodes = {nd["label"]: nd for nd in d["nodes"]}
    unit = d.get("inflow_unit", "bn")
    # flows first (under nodes)
    for f in d.get("flows", []):
        src = f["from"]
        if isinstance(src, str):
            s = nodes[src]
            x0, y0 = s["x"], s["y"]
        else:
            x0, y0 = src
        tgt = nodes[f["to"]]
        x1, y1 = tgt["x"], tgt["y"]
        ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1),
                     connectionstyle="arc3,rad=0.18", arrowstyle="-|>",
                     mutation_scale=10, color=th["gray_700"], lw=1.3,
                     zorder=1))
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        val = num(f.get("value"))
        if val is not None:
            ax.text(mx, my + 2.5, f"+{val:g}{unit}", ha="center", va="center",
                    fontsize=th["font_note"], color="white", fontweight="bold",
                    bbox=dict(boxstyle="round,pad=0.2", fc=th["gray_700"],
                              ec="none"), zorder=2)
    for s in d.get("sources", []):
        ax.text(s["x"], s["y"], s["label"], ha="center", va="center",
                fontsize=th["font_tick"], color=th["text_muted"],
                style="italic", zorder=2)
    # nodes
    for nd in d["nodes"]:
        ax.add_patch(Circle((nd["x"], nd["y"]), node_radius,
                            facecolor=th["green_bright"], edgecolor="none",
                            zorder=3))
        cagr = num(nd.get('cagr'))
        inflow = num(nd.get('inflow'))
        ax.text(nd["x"], nd["y"] + 1.3, f"{cagr:g}%" if cagr is not None else "–",
                ha="center", va="center", fontsize=th["font_tick"],
                fontweight="bold", color="white", zorder=4)
        ax.text(nd["x"], nd["y"] - 1.4, f"{inflow:+g}{unit}" if inflow is not None else "–",
                ha="center", va="center", fontsize=th["font_note"] - 0.5,
                color="white", zorder=4)
        ax.text(nd["x"], nd["y"] + node_radius + 1.6, nd["label"], ha="center",
                va="bottom", fontsize=th["font_label"], fontweight="bold",
                color=th["text"], zorder=4)
    if source:
        fig.text(0.03, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig
