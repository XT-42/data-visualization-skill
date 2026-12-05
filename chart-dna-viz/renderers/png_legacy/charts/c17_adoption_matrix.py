"""C17 — AI adoption status matrix (AI in CPG & Retail, Exhibit 1).

Value-chain sections (e.g. CPG / RETAIL), each with stage rows; every stage
holds AI-use-case chips colored by adoption status (few_started / mostly_scaled).

Data schema:
{
  "sections": [
    {"name": "CPG",
     "stages": [
       {"name": "Idea to Market",
        "cases": [{"label": "Insight to concept generation", "status": "few_started"}, ...]},
       ...]},
    ...
  ],
  "status_labels": {"few_started": "Few started", "mostly_scaled": "Mostly scaled"},
  "status_colors": {"few_started": "#D4FDF3", "mostly_scaled": "#06E1AC"}
}
"""
import math
import textwrap

from matplotlib.patches import Rectangle, FancyBboxPatch

from ._common import load_data, resolve_theme, new_fig, clean_ax, title_block

CHART_ID = "c17_adoption_matrix"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, chip_width=22, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_cgf", **theme_overrides)
    sections = d["sections"]
    scolors = d.get("status_colors", {"few_started": th["mint_pale"],
                                      "mostly_scaled": th["mint"]})
    slabels = d.get("status_labels", {"few_started": "Few started",
                                      "mostly_scaled": "Mostly scaled"})
    total_stages = sum(len(s["stages"]) for s in sections)
    max_cases = max((len(st["cases"]) for s in sections for st in s["stages"]),
                    default=1)
    if figsize is None:
        figsize = (3.0 + 2.5 * max_cases, 1.4 + 0.62 * total_stages + 0.5 * len(sections))
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.02, 0.04, 0.96, 0.86])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    # legend
    lx = 0.0
    for key in ("few_started", "mostly_scaled"):
        ax.add_patch(Rectangle((lx, 0.975), 0.02, 0.018,
                               facecolor=scolors[key], edgecolor="none"))
        ax.text(lx + 0.025, 0.984, slabels[key], va="center",
                fontsize=th["font_note"], color=th["text"])
        lx += 0.025 + 0.012 * len(slabels[key]) + 0.04

    label_w = 0.16
    cell_w = (1 - label_w) / max_cases
    units = total_stages + len(sections) * 0.7
    avail = 0.94
    u = avail / units
    y = 0.955
    for sec in sections:
        ax.add_patch(Rectangle((0, y - u * 0.6), 1, u * 0.55,
                               facecolor=th["ink"], edgecolor="none"))
        ax.text(0.01, y - u * 0.32, sec["name"], va="center",
                fontsize=th["font_label"], fontweight="bold", color="white")
        y -= u * 0.7
        for st in sec["stages"]:
            ax.text(0.005, y - u / 2, "\n".join(textwrap.wrap(st["name"], 16)),
                    va="center", fontsize=th["font_tick"], fontweight="bold",
                    color=th["text"])
            for ci, case in enumerate(st["cases"][:max_cases]):
                x0 = label_w + ci * cell_w + 0.004
                col = scolors.get(case.get("status", "few_started"),
                                  th["mint_pale"])
                ax.add_patch(FancyBboxPatch((x0, y - u + 0.006),
                                            cell_w - 0.008, u - 0.012,
                                            boxstyle="round,pad=0.002,rounding_size=0.008",
                                            facecolor=col, edgecolor="none"))
                ax.text(x0 + (cell_w - 0.008) / 2, y - u / 2,
                        "\n".join(textwrap.wrap(case["label"], chip_width)),
                        ha="center", va="center", fontsize=th["font_note"],
                        color=th["ink"], linespacing=1.15)
            y -= u
    if source:
        fig.text(0.02, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig