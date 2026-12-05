"""C21 — Technology stack layers (AI in CPG & Retail, Exhibit 7).

Horizontal colored layer bands (top -> bottom), each with a layer name,
example tools, and a right-side strategy note.

Data schema:
{
  "layers": [
    {"name": "Enterprise Orchestration", "examples": "...",
     "note": "...", "color": "#23BE61"}, ...
  ]
}
Colors cycle through [cgf_green, teal, indigo, ink, sand] if not given.
"""
import textwrap

from matplotlib.patches import Rectangle

from ._common import load_data, resolve_theme, new_fig, clean_ax, title_block

CHART_ID = "c21_tech_stack_layers"


def _tc(hexcolor):
    h = hexcolor.lstrip("#")
    return "white" if sum(int(h[i:i+2], 16) for i in (0, 2, 4)) / 3 < 150 else "#002C12"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, layer_height=0.9, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_cgf", **theme_overrides)
    layers = d["layers"]
    n = len(layers)
    cycle = [th["cgf_green"], th["teal"], th["indigo"], th["ink"], th["sand"]]
    if figsize is None:
        figsize = (11, 1.4 + layer_height * n)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.03, 0.06, 0.94, 0.80])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, n)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    band_w = 0.62
    for i, ly in enumerate(layers):
        y = n - 1 - i
        col = ly.get("color") or cycle[i % len(cycle)]
        ax.add_patch(Rectangle((0, y + 0.06), band_w, 0.88, facecolor=col,
                               edgecolor="none"))
        tc = _tc(col)
        ax.text(0.02, y + 0.66, ly.get("name", ""), fontsize=th["font_label"] + 1,
                fontweight="bold", color=tc, va="center")
        ax.text(0.02, y + 0.30, "\n".join(textwrap.wrap(ly.get("examples", ""), 46)),
                fontsize=th["font_tick"], color=tc, va="center", linespacing=1.2)
        ax.text(band_w + 0.03, y + 0.5,
                "\n".join(textwrap.wrap(ly.get("note", ""), 40)),
                fontsize=th["font_tick"], color=th["text"], va="center",
                linespacing=1.25)
    if source:
        fig.text(0.03, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig