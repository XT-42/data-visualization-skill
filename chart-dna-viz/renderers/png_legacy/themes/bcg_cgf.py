"""BCG CGF theme — palette extracted EXACTLY from the vector fill data of
"AI in CPG and Retail" (CGF x BCG). Mint / teal / indigo accent system.
"""
from .bcg_green import THEME as _BASE

THEME = dict(_BASE)
THEME.update({
    "ink": "#002C12",          # deep ink green (titles/text)
    "mint": "#06E1AC",         # primary mint accent (mostly scaled)
    "mint_pale": "#D4FDF3",    # pale mint (few started)
    "teal": "#1CA8AE",         # second tier
    "indigo": "#4A53BB",       # third tier
    "cgf_green": "#23BE61",    # value-creation layer green
    "warm_white": "#F2EEEA",
    "sand": "#E1D7CC",
    "text": "#002C12",
    "text_muted": "#4A5344",
    "green_dark": "#002C12",
    "green_bright": "#06E1AC",
})