"""BCG Retail theme — extended palette extracted EXACTLY from the vector fill
data of BCG "2026 Retail Predictions" infographic (零售趋势、信息图设计.pdf).

Superset of bcg_green: adds coral / blue / purple / yellow / warm-gray accents
used by the retail poster charts (C11-C16).
"""
from .bcg_green import THEME as _BASE

THEME = dict(_BASE)
THEME.update({
    # exact retail-poster palette
    "retail_dark": "#287540",    # poster headline / footer green
    "card_bg": "#DCF9E3",        # pale-green prediction card background
    "coral": "#F48067",          # cohort bars (C13)
    "coral_light": "#F7A491",    # KPI icon circles (C11)
    "orange": "#FFB66C",         # diverging: thrift (C16)
    "yellow_light": "#FFE68F",   # diverging: off-price / KPI icons
    "yellow": "#FFCF24",
    "blue": "#0977D7",           # donut gauge 2 (C14)
    "blue_light": "#76B9F4",     # diverging: luxury
    "purple": "#A97CDD",         # diverging: mid-tier
    "warm_gray": "#DFD7CD",      # before bar / ranked bars
    "warm_gray_2": "#E8DBD3",    # diverging companion track
    "track": "#E5E5E5",          # donut track
    "icon_black": "#0B0A08",
    # semantic defaults for retail charts
    "text": "#1A1A1A",
})