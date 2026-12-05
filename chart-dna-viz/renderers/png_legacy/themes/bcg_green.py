"""BCG Green theme — colors extracted EXACTLY from PDF vector fill data.

Source: BCG Global Wealth Report 2026 ("The Great Reordering").
Font note: the PDF uses proprietary "Henderson BCG Sans" (embedded subset,
not reusable). We substitute Arial/Helvetica as a documented assumption.
"""

THEME = {
    # --- exact palette from PDF vectors ---
    "green_dark": "#197A56",     # primary dark green
    "green_bright": "#21BF61",   # accent bright green
    "green_neon": "#7EF473",     # light neon green
    "green_pale": "#A8F0B8",     # pale green
    "green_ink": "#0E3E1B",      # deepest green
    "gray_100": "#F2F2F2",
    "gray_200": "#D4D4D4",
    "gray_300": "#B1B1B1",
    "gray_500": "#7A7A7A",
    "gray_700": "#535353",
    "gray_900": "#323232",
    "bg_dark": "#2B2D30",        # dark panel (p8 table)
    "bg_card": "#F8F8F8",        # card background (Ex9)
    # --- semantic roles ---
    "bg": "#FFFFFF",
    "text": "#1A1A1A",
    "text_muted": "#535353",
    "text_on_dark": "#FFFFFF",
    "grid": "#D4D4D4",
    "series": ["#197A56", "#21BF61", "#7EF473", "#A8F0B8", "#0E3E1B",
               "#7A7A7A", "#B1B1B1"],
    "gray_ramp": ["#323232", "#535353", "#7A7A7A", "#B1B1B1", "#D4D4D4"],
    "negative": "#B1B1B1",
    # --- typography (assumption: Arial substitutes Henderson BCG Sans) ---
    "font_family": ["Arial", "Helvetica", "Microsoft YaHei", "DejaVu Sans"],
    "font_title": 15,
    "font_subtitle": 10.5,
    "font_label": 9,
    "font_tick": 8.5,
    "font_value": 9,
    "font_note": 7.5,
    # --- layout ---
    "dpi": 200,
    "title_weight": "bold",
    "value_weight": "bold",
    "connector_style": (0, (3, 2)),   # dashed
    "connector_color": "#7A7A7A",
    "connector_width": 0.8,
}