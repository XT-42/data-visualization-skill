"""C35 — Workflow impact table (AI Value Gap, Exhibit 4).

Multi-metric rows: industry color band + workflow name + AI-type mini pie
(predictive green / generative dark) + adoption progress bar (%) + impact
dumbbell (current -> expected dots) + KPI text.

Data schema:
{
  "rows": [
    {"industry": "Technology", "workflow": "Product ideation & insights",
     "ai_type": {"predictive": 70, "genai": 30},
     "adoption": 20, "impact_current": 20, "impact_expected": 33,
     "kpi": "Revenue gains"}, ...
  ],
  "industry_colors": ["#197A56", "#21BF61"]
}
"""
import textwrap

from matplotlib.patches import Rectangle, Wedge, Circle

from ._common import load_data, resolve_theme, new_fig, clean_ax, num, title_block

CHART_ID = "c35_workflow_impact_table"


def render(data, theme=None, figsize=None, title=None, subtitle=None,
           source=None, row_height=0.7, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_consumer", **theme_overrides)
    rows = d["rows"]
    n = len(rows)
    icolors = d.get("industry_colors", [th["green_dark"], th["green_bright"]])
    if figsize is None:
        figsize = (12.5, 1.6 + row_height * n)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.02, 0.07, 0.96, 0.78])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.4, n + 0.2)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    x_ind, x_wf = 0.0, 0.13
    x_pie, x_adopt = 0.40, 0.50
    x_imp0, x_imp1 = 0.62, 0.82
    x_kpi = 0.86
    hy = n + 0.05
    for x, lab, ha in ((x_ind, "INDUSTRY", "left"), (x_wf, "WORKFLOW", "left"),
                       (x_pie, "AI TYPE", "center"), (x_adopt, "ADOPTION %", "left"),
                       ((x_imp0 + x_imp1) / 2, "IMPACT % (CURRENT -> EXPECTED)", "center"),
                       (x_kpi, "KPI", "left")):
        ax.text(x, hy, lab, ha=ha, fontsize=th["font_note"],
                fontweight="bold", color=th["text_muted"])
    amax = max([num(r.get("adoption"), 0) for r in rows] + [1])
    imax = max([num(r.get("impact_expected"), 0) for r in rows] + [1])
    bh = 0.22
    for i, r in enumerate(rows):
        y = n - 1 - i
        ic = icolors[i % len(icolors)]
        ax.add_patch(Rectangle((x_ind, y - 0.30), 0.115, 0.60, facecolor=ic,
                               edgecolor="none"))
        ax.text(x_ind + 0.0575, y, "\n".join(textwrap.wrap(r.get("industry", ""), 12)),
                ha="center", va="center", fontsize=th["font_note"],
                fontweight="bold", color="white")
        ax.text(x_wf, y, "\n".join(textwrap.wrap(r.get("workflow", ""), 26)),
                va="center", fontsize=th["font_tick"], color=th["text"])
        # mini pie
        at = r.get("ai_type", {})
        pred = num(at.get("predictive"), 50)
        gen = num(at.get("genai"), 100 - pred)
        tt = pred + gen or 1
        ax.add_patch(Wedge((x_pie, y), 0.030, 90 - 360 * pred / tt, 90,
                           facecolor=th["green_bright"], edgecolor="none"))
        ax.add_patch(Wedge((x_pie, y), 0.030, 90 - 360, 90 - 360 * pred / tt,
                           facecolor=th["gray_900"], edgecolor="none"))
        # adoption bar
        ad = num(r.get("adoption"), 0)
        ax.add_patch(Rectangle((x_adopt, y - bh / 2), 0.09, bh,
                               facecolor=th["warm_gray2"], edgecolor="none"))
        ax.add_patch(Rectangle((x_adopt, y - bh / 2), 0.09 * ad / amax, bh,
                               facecolor=th["green_bright"], edgecolor="none"))
        ax.text(x_adopt + 0.095, y, f"{ad:g}", va="center",
                fontsize=th["font_tick"], fontweight="bold", color=th["text"])
        # impact dumbbell
        c0 = num(r.get("impact_current"), 0)
        c1 = num(r.get("impact_expected"), 0)
        px0 = x_imp0 + (x_imp1 - x_imp0) * c0 / imax
        px1 = x_imp0 + (x_imp1 - x_imp0) * c1 / imax
        ax.plot([px0, px1], [y, y], color=th["tan"], lw=1.5,
                linestyle=(0, (2, 1.5)))
        ax.add_patch(Circle((px0, y), 0.012, facecolor=th["tan_dark"], edgecolor="none"))
        ax.add_patch(Circle((px1, y), 0.012, facecolor=th["green_dark"], edgecolor="none"))
        ax.text(px0, y + 0.16, f"{c0:g}", ha="center", fontsize=th["font_note"] - 0.5,
                color=th["tan_deep"])
        ax.text(px1, y + 0.16, f"{c1:g}", ha="center", fontsize=th["font_note"] - 0.5,
                color=th["green_dark"], fontweight="bold")
        ax.text(x_kpi, y, "\n".join(textwrap.wrap(r.get("kpi", ""), 14)),
                va="center", fontsize=th["font_note"], color=th["text"])
        if i < n - 1:
            ax.plot([0, 1], [y - 0.5, y - 0.5], color=th["warm_gray2"], lw=0.6)
    if source:
        fig.text(0.02, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig