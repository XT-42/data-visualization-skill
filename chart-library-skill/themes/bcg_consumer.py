"""BCG Consumer theme — palette extracted EXACTLY from the vector fill data of
"Global Consumer Radar" (Dec 2025) and "The Widening AI Value Gap / Build for
the Future 2025". Coral / red / tan / green accent system.
"""
from .bcg_green import THEME as _BASE

THEME = dict(_BASE)
THEME.update({
    "green_bright": "#21BF61",
    "green_dark": "#197A56",
    "green_ink": "#143E1F",      # deep ink green (consumer)
    "green_ink2": "#0E3E1B",
    "coral": "#F48067",          # developing / negative / laggards
    "red": "#D82216",            # developed net block / lagging
    "tan": "#C4B5A4",            # disagree / laggards / separators
    "tan_dark": "#AB947E",
    "tan_deep": "#856E57",
    "pale_green": "#A8F0B8",     # net increase / positive change
    "pale_green2": "#D3F8DC",
    "mint_mid": "#7BDDAB",
    "pale_coral": "#FCE1DC",
    "warm_white": "#F8F7F5",
    "warm_gray1": "#F0EDE8",
    "warm_gray2": "#E7E1DA",
    "warm_gray3": "#DFD7CD",     # net decrease cells
    "text": "#1A1A1A",
    "text_muted": "#535353",
})