"""Shared helpers: data loading, theme resolution, figure factory, saving."""
import json
import math
import os
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

from themes import get_theme


# ---------------------------------------------------------------- data input
def load_data(data):
    """Accept dict / list, JSON string, or path to a .json file."""
    if isinstance(data, (dict, list)):
        return data
    if isinstance(data, str):
        s = data.strip()
        if s.startswith("{") or s.startswith("["):
            return json.loads(s)
        if os.path.isfile(s):
            with open(s, encoding="utf-8") as f:
                return json.load(f)
    raise TypeError("data must be dict/list, JSON string, or a .json file path")


def df_to_records(df):
    """DataFrame -> list[dict] (NaN -> None)."""
    return json.loads(df.to_json(orient="records"))


def num(v, default=None):
    """Safe float: None/NaN/'' -> default."""
    if v is None:
        return default
    try:
        f = float(v)
        return default if math.isnan(f) else f
    except (TypeError, ValueError):
        return default


# ---------------------------------------------------------------- theme / fig
def resolve_theme(theme=None, **overrides):
    if theme is None:
        return get_theme("bcg_green", **overrides)
    if isinstance(theme, str):
        return get_theme(theme, **overrides)
    return get_theme(theme, **overrides)


def apply_rc(theme):
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": theme["font_family"],
        "axes.unicode_minus": False,
        "figure.facecolor": theme["bg"],
        "axes.facecolor": theme["bg"],
        "savefig.facecolor": theme["bg"],
        "text.color": theme["text"],
        "svg.fonttype": "none",
    })


def new_fig(w, h, theme):
    apply_rc(theme)
    fig = plt.figure(figsize=(w, h), dpi=theme["dpi"])
    return fig


def clean_ax(ax):
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xticks([])
    ax.set_yticks([])
    return ax


def title_block(fig, title, subtitle=None, theme=None, x=0.055, y=0.985):
    """BCG-style exhibit header: small caps 'EXHIBIT'-like subtitle above title."""
    th = theme
    if subtitle:
        fig.text(x, y, subtitle.upper(), fontsize=th["font_note"] + 1,
                 color=th["green_dark"], fontweight="bold", va="top")
        y -= 0.022
    if title:
        fig.text(x, y, title, fontsize=th["font_title"],
                 fontweight=th["title_weight"], va="top", color=th["text"])
    return y


def source_note(fig, text, theme, x=0.055, y=0.012):
    if text:
        fig.text(x, y, text, fontsize=th_note(theme), color=theme["text_muted"],
                 va="bottom")


def th_note(theme):
    return theme["font_note"]


# ---------------------------------------------------------------- text utils
def wrap(text, width):
    if text is None:
        return ""
    return "\n".join(textwrap.wrap(str(text), width=width)) or ""


def fmt_pct(v, decimals=0, suffix="%"):
    v = num(v)
    if v is None:
        return "–"
    return f"{v:.{decimals}f}{suffix}"


def fmt_num(v, decimals=1):
    v = num(v)
    if v is None:
        return "–"
    return f"{v:.{decimals}f}"


# ---------------------------------------------------------------- output
def save(fig, path_base, formats=("png", "svg"), dpi=None, close=True):
    """Save figure to path_base (no extension). Returns list of paths."""
    os.makedirs(os.path.dirname(os.path.abspath(path_base)), exist_ok=True)
    paths = []
    for ext in formats:
        p = f"{path_base}.{ext}"
        fig.savefig(p, format=ext, dpi=dpi or fig.dpi,
                    bbox_inches="tight", pad_inches=0.15)
        paths.append(p)
    if close:
        plt.close(fig)
    return paths


def nice_max(v, headroom=1.12):
    v = num(v, 0)
    return v * headroom if v > 0 else 1.0
