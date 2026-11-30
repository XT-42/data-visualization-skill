"""C40 — Cleveland dot distribution plot (State of the Consumer 2026, Ex8).

Rows = items (optionally grouped), each row carries several dots = series
(e.g. generations) on a shared 0-100 horizontal axis. An optional "overall"
reference can be drawn as a faint marker. Single-hue ramp distinguishes series.

Data schema:
{
  "rows": [
    {"label": "I go to secondhand shops", "group": "Replacing with alternatives",
     "values": {"Gen Z": 55, "Millennial": 53, "Gen X": 47, "Boomer": 40}}, ...
  ],
  "series": [{"name": "Gen Z", "color": "#0D2156"},
             {"name": "Millennial", "color": "#1E58A8"},
             {"name": "Gen X", "color": "#00B7F1"},
             {"name": "Boomer", "color": "#9CDCF9"}],
  "xmax": 100
}
"""
import textwrap

from matplotlib.patches import Circle

from ._common import load_data, resolve_theme, new_fig, clean_ax, num, title_block

CHART_ID = "c40_dot_distribution"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, row_height=0.42, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "mckinsey", **theme_overrides)
    rows = d["rows"]
    series = d["series"]
    n = len(rows)
    xmax = d.get("xmax", 100)
    if figsize is None:
        figsize = (10.5, 1.8 + row_height * n)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.30, 0.08, 0.66, 0.78])
    clean_ax(ax)
    ax.set_xlim(0, xmax)
    ax.set_ylim(-0.6, n - 0.2)
    if title or subtitle:
        title_block(fig, title, subtitle, th)
    # x grid + ticks at top
    for t in range(0, int(xmax) + 1, 20):
        ax.plot([t, t], [-0.5, n - 0.3], color=th["gray_c"], lw=0.6, zorder=0)
        ax.text(t, n - 0.15, str(t), ha="center", va="bottom",
                fontsize=th["font_note"], color=th["text_muted"])
    smap = {s["name"]: s.get("color", th["blue"]) for s in series}
    prev_group = None
    for i, r in enumerate(rows):
        y = n - 1 - i
        g = r.get("group")
        if g and g != prev_group:
            ax.text(-0.02 * xmax, y + 0.45, g, ha="left", va="bottom",
                    fontsize=th["font_note"], fontweight="bold",
                    color=th["text_muted"], transform=ax.get_yaxis_transform())
        prev_group = g or prev_group
        ax.text(-0.01 * xmax, y, "\n".join(textwrap.wrap(r.get("label", ""), 34)),
                ha="right", va="center", fontsize=th["font_note"],
                color=th["text"], transform=ax.get_yaxis_transform())
        ax.plot([0, xmax], [y, y], color=th["gray_c"], lw=0.5, zorder=0)
        for s in series:
            v = num(r.get("values", {}).get(s["name"]))
            if v is None:
                continue
            ax.add_patch(Circle((v, y), xmax * 0.012, facecolor=smap[s["name"]],
                                edgecolor="white", lw=0.5, zorder=3))
    # legend
    lx = 0.30
    for s in series:
        fig.patches.append(Circle((lx, 0.025), 0.006, transform=fig.transFigure,
                           facecolor=smap[s["name"]], edgecolor="none"))
        fig.text(lx + 0.012, 0.025, s["name"], va="center",
                 fontsize=th["font_note"], color=th["text"])
        lx += 0.012 + 0.007 * len(s["name"]) + 0.03
    if source:
        fig.text(0.30, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig