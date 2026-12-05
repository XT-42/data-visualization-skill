"""BCG Payments theme — palette extracted EXACTLY from the vector data of
"Global Payments Report 2026: The Burden of Proof". Neon-green accent system
with a multi-hue series palette for TSR benchmarking.
"""
from .bcg_green import THEME as _BASE

THEME = dict(_BASE)
THEME.update({
    "neon": "#96F877",         # cover / highlight neon green
    "pay_ink": "#0C2B15",      # deep ink (S&P 500 / dark bars)
    "pay_teal": "#038C8C",     # BNPL line
    "pay_amber": "#E8AB00",    # digital assets line
    "pay_indigo": "#454AC1",   # card issuers line
    "pay_green": "#08722E",    # deep green line
    "pay_mint": "#00E2AD",
    "pay_brown": "#843B09",
    "pay_olive": "#A08307",
    "pale_1": "#D6F6DE",
    "pale_2": "#85DDA8",
    "pale_3": "#E3FDDB",
    "text": "#111111",
    "green_dark": "#0C2B15",
    "green_bright": "#21BF61",
    # ordered series palette for multi-line benchmarks
    "series": ["#038C8C", "#E8AB00", "#454AC1", "#08722E", "#843B09",
               "#00E2AD", "#B1B1B1", "#A08307", "#535353", "#21BF61"],
})