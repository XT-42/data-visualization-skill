"""Dark variant theme (for C04-style dark panels). Same exact BCG palette."""
from .bcg_green import THEME as _BASE

THEME = dict(_BASE)
THEME.update({
    "bg": "#2B2D30",
    "text": "#FFFFFF",
    "text_muted": "#B1B1B1",
    "text_on_dark": "#FFFFFF",
    "grid": "#535353",
    "bg_card": "#3A3D41",
})