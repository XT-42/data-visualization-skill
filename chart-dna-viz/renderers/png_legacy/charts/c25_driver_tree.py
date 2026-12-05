"""C25 — NNA driver tree + lever cards (Global Wealth Report 2025, Exhibit 6).

Left: a small numeric driver tree (nodes with % badges connected by edges).
Right: module cards, each a numbered lever list; highlighted levers get a
pale-green background.

Data schema:
{
  "tree": {
    "nodes": [{"id": "nna", "label": "Net new assets", "value": "4%", "x": 0, "y": 2},
              ...],
    "edges": [["nna", "existing"], ...]
  },
  "modules": [
    {"name": "Client acquisition",
     "levers": [{"id": "1.1", "text": "...", "highlight": true}, ...]}, ...
  ]
}
Tree x,y are abstract grid coords (auto-scaled). Lever text is parameterized.
"""
import textwrap

from matplotlib.patches import Rectangle, Circle, FancyBboxPatch

from ._common import load_data, resolve_theme, new_fig, clean_ax, title_block

CHART_ID = "c25_driver_tree"


def render(data, theme=None, figsize=(12.5, 6.5), title=None, subtitle=None,
           source=None, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_green", **theme_overrides)
    fig = new_fig(*figsize, theme=th)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    # ---- left: tree ----
    tax = fig.add_axes([0.03, 0.08, 0.30, 0.78])
    clean_ax(tax)
    tree = d.get("tree", {"nodes": [], "edges": []})
    nodes = {nd["id"]: nd for nd in tree["nodes"]}
    xs = [nd["x"] for nd in tree["nodes"]] or [0]
    ys = [nd["y"] for nd in tree["nodes"]] or [0]
    x0, x1 = min(xs), max(xs)
    y0, y1 = min(ys), max(ys)
    tax.set_xlim(x0 - 0.6, x1 + 0.6)
    tax.set_ylim(y0 - 0.6, y1 + 0.6)
    for a, b in tree["edges"]:
        na, nb = nodes[a], nodes[b]
        tax.plot([na["x"], nb["x"]], [na["y"], nb["y"]], color=th["gray_300"],
                 lw=1.2, zorder=1)
    for nd in tree["nodes"]:
        tax.add_patch(Circle((nd["x"], nd["y"]), 0.28, facecolor=th["gray_900"],
                             edgecolor="none", zorder=2))
        tax.text(nd["x"], nd["y"], nd.get("value", ""), ha="center", va="center",
                 fontsize=th["font_note"], fontweight="bold",
                 color=th["green_neon"], zorder=3)
        tax.text(nd["x"], nd["y"] - 0.42, "\n".join(textwrap.wrap(nd["label"], 12)),
                 ha="center", va="top", fontsize=th["font_note"],
                 color=th["text"], zorder=3)

    # ---- right: module cards ----
    rax = fig.add_axes([0.37, 0.08, 0.60, 0.78])
    clean_ax(rax)
    rax.set_xlim(0, 1)
    rax.set_ylim(0, 1)
    modules = d["modules"]
    nm = len(modules)
    mw = 1 / nm
    for mi, m in enumerate(modules):
        x0 = mi * mw + 0.006
        w = mw - 0.012
        rax.add_patch(Rectangle((x0, 0.86), w, 0.12, facecolor=th["gray_200"],
                                edgecolor="none"))
        rax.text(x0 + w / 2, 0.92, f"{mi+1}. " + m["name"], ha="center",
                 va="center", fontsize=th["font_label"], fontweight="bold",
                 color=th["text"])
        levers = m["levers"]
        nl = len(levers)
        top, bot = 0.84, 0.02
        lh = (top - bot) / max(nl, 1)
        for li, lv in enumerate(levers):
            yy = top - (li + 1) * lh
            bg = th["green_pale"] if lv.get("highlight") else th["gray_100"]
            rax.add_patch(FancyBboxPatch((x0, yy + 0.004), w, lh - 0.008,
                          boxstyle="round,pad=0.002,rounding_size=0.006",
                          facecolor=bg, edgecolor="none"))
            txt = f'{lv.get("id", "")} {lv.get("text", "")}'
            rax.text(x0 + 0.012, yy + lh / 2,
                     "\n".join(textwrap.wrap(txt, 30)), va="center",
                     fontsize=th["font_note"], color=th["text"], linespacing=1.15)
    if source:
        fig.text(0.03, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig