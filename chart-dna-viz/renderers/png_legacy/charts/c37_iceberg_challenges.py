"""C37 — Iceberg model + challenge bars (AI Value Gap, Exhibit 10).

Left: an iceberg split into zones (above water = algorithms/technology, below
water = people/organization/processes) with percentage labels. Right: ranked
horizontal bars of key challenges, two-color (highlight vs muted).

Data schema:
{
  "iceberg": [{"label": "Algorithms", "pct": 10, "zone": "above"},
              {"label": "Technology", "pct": 20, "zone": "above"},
              {"label": "People, organization & processes", "pct": 70, "zone": "below"}],
  "challenges": [{"label": "Scalable stack", "value": 72, "highlight": true}, ...],
  "waterline_label": "Visible vs. hidden roadblocks"
}
"""
import textwrap

from matplotlib.patches import Rectangle, Polygon

from ._common import load_data, resolve_theme, new_fig, clean_ax, num, title_block

CHART_ID = "c37_iceberg_challenges"


def render(data, theme=None, figsize=(12.5, 6.2), title=None, subtitle=None,
           source=None, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_consumer", **theme_overrides)
    fig = new_fig(*figsize, theme=th)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    # ---- left: iceberg ----
    iax = fig.add_axes([0.03, 0.08, 0.30, 0.78])
    clean_ax(iax)
    iax.set_xlim(0, 1)
    iax.set_ylim(0, 1)
    ice = d.get("iceberg", [])
    above = [z for z in ice if z.get("zone") == "above"]
    below = [z for z in ice if z.get("zone") == "below"]
    water = 0.62
    iax.add_patch(Rectangle((0, water), 1, 1 - water, facecolor=th["warm_gray1"],
                            edgecolor="none"))
    iax.plot([0, 1], [water, water], color=th["tan_dark"], lw=1.0,
             linestyle=(0, (3, 2)))
    # above-water triangle (tip)
    iax.add_patch(Polygon([(0.30, water), (0.70, water), (0.50, 0.95)],
                          closed=True, facecolor=th["green_bright"], edgecolor="none"))
    # below-water mass
    iax.add_patch(Polygon([(0.20, water), (0.80, water), (0.92, 0.08), (0.08, 0.08)],
                          closed=True, facecolor=th["green_dark"], edgecolor="none"))
    ay = 0.80
    for z in above:
        iax.text(0.5, ay, f'{z["label"]}  {num(z.get("pct"),0):g}%', ha="center",
                 va="center", fontsize=th["font_note"], fontweight="bold",
                 color=th["green_ink"])
        ay -= 0.07
    by = 0.40
    for z in below:
        iax.text(0.5, by, "\n".join(textwrap.wrap(z["label"], 22)), ha="center",
                 va="center", fontsize=th["font_label"], fontweight="bold",
                 color="white")
        iax.text(0.5, by - 0.10, f'{num(z.get("pct"),0):g}%', ha="center",
                 va="center", fontsize=th["font_title"], fontweight="bold",
                 color="white")
        by -= 0.22

    # ---- right: challenge bars ----
    cax = fig.add_axes([0.38, 0.08, 0.60, 0.78])
    clean_ax(cax)
    ch = d.get("challenges", [])
    n = len(ch)
    cax.set_xlim(0, 1)
    cax.set_ylim(-0.5, n - 0.2)
    vmax = max([num(c.get("value"), 0) for c in ch] + [1])
    x0, x1 = 0.34, 0.92
    scale = (x1 - x0) / vmax
    bh = 0.30
    cax.text(x0, n - 0.05, "Key challenges named by respondents (%)",
             fontsize=th["font_note"], fontweight="bold", color=th["text_muted"])
    for i, c in enumerate(ch):
        y = n - 1 - i
        v = num(c.get("value"), 0)
        col = th["green_bright"] if c.get("highlight") else th["tan"]
        cax.text(0.0, y, "\n".join(textwrap.wrap(c.get("label", ""), 26)),
                 va="center", fontsize=th["font_note"], color=th["text"])
        cax.add_patch(Rectangle((x0, y - bh / 2), max(v * scale, 0.003), bh,
                                facecolor=col, edgecolor="none"))
        cax.text(x0 + v * scale + 0.01, y, f"{v:g}", va="center",
                 fontsize=th["font_note"], fontweight="bold", color=th["text"])
    if source:
        fig.text(0.03, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig