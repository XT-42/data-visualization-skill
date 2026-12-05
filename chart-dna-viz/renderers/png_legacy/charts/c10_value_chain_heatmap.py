"""C10 — Value-chain AI penetration heatmap matrix (Exhibit 10, p22).

Columns = value-chain stages (header shows stage name + capacity-unlock %).
Rows = 4 AI-penetration tiers, color-coded:
  primarily_ai   -> pale green  (#A8F0B8, dark text)
  ai_augmented   -> dark green  (#197A56, white text)
  top_opportunity-> bright green(#21BF61, white text + dot marker)
  human_led      -> light gray  (#D4D4D4, dark text)

Data schema:
{
  "stages": [
    {"name": "Client acquisition", "unlock": "20%-25%",
     "cells": {"primarily_ai": "Campaign design & execution",
               "ai_augmented": "Prospect discovery & lead scoring",
               "top_opportunity": "Personalized outreach",
               "human_led": "Relationship-based referrals"}}, ...
  ],
  "tier_labels": {"primarily_ai": "Primarily AI (80%+ AI)", ...},
  "unlock_label": "AI capacity unlock"
}
Missing cells render blank. Any number of stages works (auto column width).
"""
import textwrap

from matplotlib.patches import Rectangle, Circle

from ._common import load_data, resolve_theme, new_fig, clean_ax, title_block

CHART_ID = "c10_value_chain_heatmap"

TIERS = ["primarily_ai", "ai_augmented", "top_opportunity", "human_led"]


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, wrap_width=16, show_legend=True, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme, **theme_overrides)
    stages = d["stages"]
    ns = len(stages)
    if figsize is None:
        figsize = (2.0 + 1.55 * ns, 7.0)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.03, 0.10, 0.94, 0.76])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    tier_colors = {
        "primarily_ai": (th["green_pale"], th["green_ink"]),
        "ai_augmented": (th["green_dark"], "white"),
        "top_opportunity": (th["green_bright"], "white"),
        "human_led": (th["gray_200"], th["text"]),
    }
    head_h = 0.17
    rh = (1 - head_h - 0.01) / len(TIERS)
    cw = 1 / ns

    for j, s in enumerate(stages):
        x0 = j * cw + 0.004
        w = cw - 0.008
        ax.text(x0 + w / 2, 0.985, "\n".join(textwrap.wrap(s.get("name", ""), 18)),
                ha="center", va="top", fontsize=th["font_label"],
                fontweight="bold", color=th["text"])
        ax.text(x0 + w / 2, 1 - head_h + 0.045, s.get("unlock", ""),
                ha="center", va="center", fontsize=th["font_subtitle"] + 2,
                fontweight="bold", color=th["green_dark"])
        cells = s.get("cells", {})
        for ti, tier in enumerate(TIERS):
            y1 = 1 - head_h - ti * rh - 0.006
            h = rh - 0.012
            txt = cells.get(tier)
            if not txt:
                continue
            bg, fg = tier_colors[tier]
            ax.add_patch(Rectangle((x0, y1 - h), w, h, facecolor=bg,
                                   edgecolor="none"))
            ax.text(x0 + w / 2, y1 - h / 2,
                    "\n".join(textwrap.wrap(str(txt), wrap_width)),
                    ha="center", va="center", fontsize=th["font_tick"],
                    color=fg, linespacing=1.3)
            if tier == "top_opportunity":
                ax.add_patch(Circle((x0 + 0.012, y1 - 0.014), 0.006,
                                    facecolor="white", edgecolor="none"))

    if show_legend:
        labels = d.get("tier_labels", {
            "primarily_ai": "Primarily AI (80%+ AI)",
            "ai_augmented": "AI-augmented (50%+ AI)",
            "top_opportunity": "Top opportunities",
            "human_led": "Human-led (10-20% AI)"})
        lx = 0.03
        for tier in TIERS:
            bg, _ = tier_colors[tier]
            fig.add_artist(Rectangle((lx, 0.045), 0.014, 0.022,
                                     transform=fig.transFigure,
                                     facecolor=bg, edgecolor="none"))
            fig.text(lx + 0.02, 0.056, labels.get(tier, tier), va="center",
                     fontsize=th["font_tick"], color=th["text"])
            lx += 0.02 + 0.0058 * len(labels.get(tier, tier)) + 0.022
        fig.text(lx + 0.01, 0.056, "XX% = " + d.get("unlock_label",
                 "AI capacity unlock"), va="center",
                 fontsize=th["font_tick"], color=th["text_muted"])
    if source:
        fig.text(0.03, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig