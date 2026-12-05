"""C20 — Today -> Future process comparison (AI in CPG & Retail, Exhibit 6).

Two columns (TODAY / FUTURE), each a vertical list of numbered steps, with a
central arrow indicating the shift. Keywords can be highlighted.

Data schema:
{
  "left":  {"title": "Manual, cadence-driven process",
            "steps": [{"title": "...", "body": "..."}, ...]},
  "right": {"title": "Orchestrated, always-on model",
            "steps": [{"title": "...", "body": "..."}, ...]},
  "left_label": "TODAY", "right_label": "FUTURE"
}
"""
import textwrap

from matplotlib.patches import Rectangle, FancyArrow, Circle

from ._common import load_data, resolve_theme, new_fig, clean_ax, title_block

CHART_ID = "c20_today_future_flow"


def render(data, theme=None, figsize=(11, 5.2), title=None, subtitle=None,
           source=None, **theme_overrides):
    d = load_data(data)
    th = resolve_theme(theme or "bcg_cgf", **theme_overrides)
    fig = new_fig(*figsize, theme=th)
    ax = fig.add_axes([0.03, 0.06, 0.94, 0.80])
    clean_ax(ax)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    if title or subtitle:
        title_block(fig, title, subtitle, th)

    cols = [(0.0, 0.42, d["left"], d.get("left_label", "TODAY"), th["sand"]),
            (0.58, 1.0, d["right"], d.get("right_label", "FUTURE"), th["mint_pale"])]
    for x0, x1, col, lab, bg in cols:
        ax.add_patch(Rectangle((x0, 0.0), x1 - x0, 0.97, facecolor=bg,
                               edgecolor="none"))
        ax.text(x0 + 0.02, 0.93, lab, fontsize=th["font_note"],
                fontweight="bold", color=th["ink"], va="top")
        ax.text(x0 + 0.02, 0.87, "\n".join(textwrap.wrap(col["title"], 34)),
                fontsize=th["font_label"], fontweight="bold", color=th["ink"],
                va="top")
        steps = col["steps"]
        ns = len(steps)
        top, bot = 0.72, 0.04
        sh = (top - bot) / ns
        for i, s in enumerate(steps):
            yc = top - (i + 0.5) * sh
            ax.add_patch(Circle((x0 + 0.035, yc + sh * 0.28), 0.016,
                                facecolor=th["mint"], edgecolor="none"))
            ax.text(x0 + 0.035, yc + sh * 0.28, str(i + 1), ha="center",
                    va="center", fontsize=th["font_note"], fontweight="bold",
                    color=th["ink"])
            ax.text(x0 + 0.065, yc + sh * 0.30, s.get("title", ""),
                    fontsize=th["font_label"], fontweight="bold",
                    color=th["ink"], va="center")
            ax.text(x0 + 0.065, yc + sh * 0.10,
                    "\n".join(textwrap.wrap(s.get("body", ""), 40)),
                    fontsize=th["font_tick"], color=th["text"], va="top",
                    linespacing=1.25)
    ax.add_patch(FancyArrow(0.455, 0.5, 0.07, 0, width=0.02, head_width=0.06,
                            head_length=0.025, length_includes_head=True,
                            facecolor=th["mint"], edgecolor="none"))
    if source:
        fig.text(0.03, 0.005, source, fontsize=th["font_note"],
                 color=th["text_muted"], va="bottom")
    return fig