"""Theme registry. Usage: from themes import get_theme."""
import copy

from . import (bcg_green, bcg_dark, bcg_retail, bcg_cgf, bcg_payments,
               bcg_consumer, mckinsey)

_THEMES = {"bcg_green": bcg_green.THEME, "bcg_dark": bcg_dark.THEME,
           "bcg_retail": bcg_retail.THEME, "bcg_cgf": bcg_cgf.THEME,
           "bcg_payments": bcg_payments.THEME, "bcg_consumer": bcg_consumer.THEME,
           "mckinsey": mckinsey.THEME}


def get_theme(name="bcg_green", **overrides):
    """Return a theme dict. `name` may be a registered name or a dict.

    Any keyword overrides are merged on top (e.g. green_dark="#005500").
    """
    base = copy.deepcopy(_THEMES["bcg_green"])
    for palette in _THEMES.values():
        for key, value in palette.items():
            base.setdefault(key, copy.deepcopy(value))
    if isinstance(name, dict):
        base.update(name)
    else:
        if name not in _THEMES:
            raise KeyError(f"unknown theme '{name}', available: {list(_THEMES)}")
        base.update(copy.deepcopy(_THEMES[name]))
    base.update(overrides)
    return base


def list_themes():
    return list(_THEMES)
