"""McKinsey theme — palettes extracted EXACTLY from the vector fill data of four
McKinsey reports: Global Trade 2026 update, State of Fashion 2026, State of the
Consumer 2026, and State of Grocery Retail Europe 2026. Multi-hue system:
navy/blue ramp (consumer), purple ramp (grocery), trade hues, fashion accents.
"""
from .bcg_green import THEME as _BASE

THEME = dict(_BASE)
THEME.update({
    # consumer navy -> light blue ramp
    "navy": "#0D2156",
    "navy2": "#173F7B",
    "blue": "#1E58A8",
    "cyan": "#00B7F1",
    "lightblue": "#9CDCF9",
    # grocery purple ramp
    "purple": "#783970",
    "purple_mid": "#9C6C94",
    "purple_light": "#C5A7C1",
    "purple_pale": "#D0BDCD",
    # trade hues
    "trade_us": "#061F79",
    "trade_blue": "#2251FF",
    "trade_cyan": "#00A9F4",
    "trade_teal": "#20E9DA",
    "trade_asean": "#14B8AB",
    "trade_china": "#9C217D",
    "trade_gray": "#B3B3B3",
    # fashion accents
    "red": "#E52B17",
    "orange": "#F3A300",
    "green": "#62B776",
    "deepblue": "#0A466C",
    # grays
    "gray_a": "#BCBEC0",
    "gray_b": "#D1D3D4",
    "gray_c": "#E6E7E8",
    "gray_d": "#F2F2F2",
    "text": "#231F20",
    "text_muted": "#6D6E71",
    "green_dark": "#0D2156",
    "green_bright": "#1E58A8",
})