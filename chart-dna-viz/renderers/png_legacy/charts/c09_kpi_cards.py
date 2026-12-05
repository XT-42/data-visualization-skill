"""C09 — KPI + six-card value infographic (Exhibit 9, p18/p21).

Three bands: top KPI row (big green numbers), middle card grid
(title + body + green pill tag), bottom summary banner.
Fully text-parameterized; card count adapts (default 3 columns).

Data schema:
{
  "kpis":  [{"value": "10%-25%", "label": "Improved conversion rate",
             "note": "AI-powered lead scoring"}, ...],
  "cards": [{"title": "Smarter targeting and retention",
             "body": "ML-driven lead scoring ...",
             "tag": "Predictive, not reactive"}, ...],
  "banner": "The compounding flywheel: ...",
  "card_columns": 3
}
"""
import math
import textwrap

from matplotlib.patches import Rectangle, FancyBboxPatch

from ._common import load_data, resolve_theme, new_fig, clean_ax, title_block

CHART_ID = "c09_kpi_cards"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, body_width=40, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme, **theme_overrides)
    kpis = d.get("kpis", [])
    cards = d.get("cards", [])
    banner = d.get("banner", "")
    ncol = d.get("card_columns", 3)
    nrow = math.ceil(len(cards) / ncol) if cards else 0
    if figsize is None:
        figsize = (12, 2.2 + 2.1 * nrow + (0.8 if banner else 0))
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.04, 0.04, 0.92, 0.82])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    banner_h = 0.12 if banner else 0.0
    kpi_h = 0.20 if kpis else 0.0
    grid_top = 1 - kpi_h - 0.03
    grid_bot = banner_h + 0.03

    # --- KPI row ---
    if kpis:
        kw = 1 / len(kpis)
        for i, k in enumerate(kpis):
            xc = (i + 0.06) * kw
            ax.text(xc, 0.98, k.get("value", ""), va="top",
                    fontsize=th["font_title"] + 7, fontweight="bold",
                    color=th["green_dark"])
            ax.text(xc, 0.875, k.get("label", ""), va="top",
                    fontsize=th["font_label"] + 0.5, fontweight="bold",
                    color=th["text"])
            ax.text(xc, 0.845, "\n".join(textwrap.wrap(k.get("note", ""), 30)),
                    va="top", fontsize=th["font_note"],
                    color=th["text_muted"])
            if i:
                ax.plot([i * kw - 0.01, i * kw - 0.01], [0.82, 0.99],
                        color=th["gray_200"], lw=0.8)

    # --- card grid ---
    if cards:
        cw = 1 / ncol
        ch = (grid_top - grid_bot) / nrow
        for i, c in enumerate(cards):
            cx, cy = i % ncol, i // ncol
            x0 = cx * cw + 0.006
            y1 = grid_top - cy * ch - 0.008
            w, h = cw - 0.012, ch - 0.016
            ax.add_patch(Rectangle((x0, y1 - h), w, h,
                                   facecolor=th["bg_card"], edgecolor="none"))
            ax.text(x0 + 0.015, y1 - 0.02, c.get("title", ""), va="top",
                    fontsize=th["font_label"] + 0.5, fontweight="bold",
                    color=th["green_dark"])
            ax.text(x0 + 0.015, y1 - 0.065,
                    "\n".join(textwrap.wrap(c.get("body", ""), body_width)),
                    va="top", fontsize=th["font_tick"], color=th["text"],
                    linespacing=1.35)
            tag = c.get("tag", "")
            if tag:
                tw = min(0.012 * len(tag) + 0.03, w - 0.03)
                ax.add_patch(FancyBboxPatch(
                    (x0 + 0.015, y1 - h + 0.018), tw, 0.038,
                    boxstyle="round,pad=0.004,rounding_size=0.018",
                    facecolor=th["green_bright"], edgecolor="none"))
                ax.text(x0 + 0.015 + tw / 2, y1 - h + 0.037, tag,
                        ha="center", va="center", fontsize=th["font_note"],
                        fontweight="bold", color="white")

    # --- banner ---
    if banner:
        ax.add_patch(Rectangle((0, 0.005), 1, banner_h - 0.015,
                               facecolor=th["green_pale"], edgecolor="none"))
        ax.add_patch(Rectangle((0, 0.005), 0.008, banner_h - 0.015,
                               facecolor=th["green_dark"], edgecolor="none"))
        ax.text(0.025, (banner_h - 0.01) / 2,
                "\n".join(textwrap.wrap(banner, 110)), va="center",
                fontsize=th["font_label"], color=th["green_ink"],
                fontweight="bold", linespacing=1.4)

    if source:
        fig.text(0.04, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig