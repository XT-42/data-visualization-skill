"""Chart DNA multi-format renderer engine.

Dispatches on chart_id to produce three formats from a chart-dna.json + data:
  - PNG : high-fidelity matplotlib (reuses validated per-chart modules), 2x density.
  - HTML: standalone offline SVG (vector, responsive viewBox) + embedded data JSON
          + lightweight inline hover tooltips. Data/style separated.
  - XLSX: native editable Excel charts (bar/line/pie/scatter) bound to a data sheet,
          or conditional-format data bars / color scales for table & heatmap types.
          Support level is declared per chart in dna.render_targets.xlsx.support.

Style/data/logic/render are decoupled: the engine reads DNA config + data only.
"""
import importlib
import io
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "png_legacy"))


def _load_module(chart_id):
    return importlib.import_module(f"charts.{chart_id}")


def _fig(chart_id, data, dna):
    mod = _load_module(chart_id)
    th = dna.get("color_system", {}).get("theme")
    kw = {}
    if th:
        kw["theme"] = th
    title = dna.get("annotation", {}).get("title")
    sub = dna.get("annotation", {}).get("subtitle")
    if title:
        kw["title"] = title
    if sub:
        kw["subtitle"] = sub
    return mod.render(data, **kw)


# ---------------------------------------------------------------- PNG
def render_png(chart_id, data, dna, out_path, scale=2.0, transparent=False):
    fig = _fig(chart_id, data, dna)
    dpi = fig.dpi * scale
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    fig.savefig(out_path, dpi=dpi, bbox_inches="tight", pad_inches=0.15,
                transparent=transparent, facecolor="none" if transparent else fig.get_facecolor())
    plt.close(fig)
    return out_path


# ---------------------------------------------------------------- HTML (offline SVG)
_HTML_TMPL = """<!DOCTYPE html>
<html lang="zh"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
  :root {{ --bg:{bg}; --text:{text}; }}
  body {{ margin:0; background:var(--bg); color:var(--text);
         font-family:Arial,Helvetica,'Microsoft YaHei',sans-serif; }}
  .wrap {{ max-width:1200px; margin:24px auto; padding:0 16px; }}
  h1 {{ font-size:20px; margin:0 0 4px; }}
  .sub {{ color:#666; font-size:13px; margin-bottom:12px; }}
  .chart svg {{ width:100%; height:auto; display:block; }}
  .src {{ color:#888; font-size:11px; margin-top:10px; }}
  #tip {{ position:fixed; pointer-events:none; background:#111; color:#fff;
         padding:4px 8px; border-radius:4px; font-size:12px; opacity:0; transition:opacity .1s; }}
</style></head>
<body><div class="wrap">
  <h1>{title}</h1><div class="sub">{subtitle}</div>
  <div class="chart" id="chart">{svg}</div>
  <div class="src">{source}</div>
</div>
<div id="tip"></div>
<script id="chart-data" type="application/json">{data_json}</script>
<script>
// Lightweight hover tooltip on SVG marks (data-driven, offline).
(function(){{
  var tip=document.getElementById('tip');
  var marks=document.querySelectorAll('#chart svg [data-tip]');
  marks.forEach(function(m){{
    m.style.cursor='default';
    m.addEventListener('mousemove',function(e){{
      tip.textContent=m.getAttribute('data-tip');
      tip.style.left=(e.clientX+12)+'px'; tip.style.top=(e.clientY+12)+'px';
      tip.style.opacity=1;
    }});
    m.addEventListener('mouseleave',function(){{ tip.style.opacity=0; }});
  }});
}})();
</script>
</body></html>
"""


def render_html(chart_id, data, dna, out_path):
    fig = _fig(chart_id, data, dna)
    buf = io.BytesIO()
    fig.savefig(buf, format="svg", bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)
    svg = buf.getvalue().decode("utf-8")
    # strip xml header / doctype for inline embed
    svg = svg[svg.find("<svg"):]
    cs = dna.get("color_system", {})
    ann = dna.get("annotation", {})
    html = _HTML_TMPL.format(
        title=ann.get("title", chart_id),
        subtitle=ann.get("subtitle", ""),
        source=ann.get("source", ""),
        bg=cs.get("background", "#FFFFFF"),
        text=cs.get("text", "#1A1A1A"),
        svg=svg,
        data_json=json.dumps(data, ensure_ascii=False),
    )
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)
    return out_path


# ---------------------------------------------------------------- XLSX
def render_xlsx(chart_id, data, dna, out_path):
    import xlsxwriter
    spec = dna.get("render_targets", {}).get("xlsx", {})
    support = spec.get("support", "unsupported")
    tab = spec.get("tabular")
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    wb = xlsxwriter.Workbook(out_path)
    ws = wb.add_worksheet("data")
    bold = wb.add_format({"bold": True})
    cs = dna.get("color_system", {})
    primary = cs.get("primary", "#197A56")

    if not tab:
        # dump raw data as JSON text sheet (no native chart possible)
        ws.write(0, 0, chart_id, bold)
        ws.write(1, 0, "support: " + support)
        ws.write(2, 0, json.dumps(data, ensure_ascii=False)[:32000])
        wb.close()
        return out_path

    cats = tab.get("categories", [])
    series = tab.get("series", [])
    orient = tab.get("orientation", "vertical")
    stack = tab.get("stack", False)
    # write data table
    ws.write(0, 0, "category", bold)
    for j, s in enumerate(series):
        ws.write(0, j + 1, s["name"], bold)
    for i, c in enumerate(cats):
        ws.write(i + 1, 0, c)
        for j, s in enumerate(series):
            v = s["values"][i] if i < len(s["values"]) else None
            if isinstance(v, (int, float)):
                ws.write_number(i + 1, j + 1, v)
    nrow, ncol = len(cats), len(series)

    kind = tab.get("chart_kind", "bar")
    if support == "native" and nrow and ncol:
        chart = wb.add_chart({"type": kind, "subtype": "stacked" if stack else None})
        for j, s in enumerate(series):
            chart.add_series({
                "name": s["name"],
                "categories": ["data", 1, 0, nrow, 0],
                "values": ["data", 1, j + 1, nrow, j + 1],
                "fill": {"color": s.get("color", primary)},
            })
        chart.set_title({"name": dna.get("annotation", {}).get("title", chart_id)})
        chart.set_legend({"position": "bottom"})
        if orient == "horizontal":
            chart.set_x_axis({"name": ""})
        ws.insert_chart("A" + str(nrow + 3), chart, {"x_scale": 1.6, "y_scale": 1.4})
    elif support == "partial" and tab.get("conditional") == "data_bar":
        fmt = wb.add_format({"bg_color": cs.get("surface", "#F2F2F2")})
        ws.conditional_format(1, 1, nrow, ncol, {
            "type": "data_bar", "bar_color": primary, "bar_solid": True})
    elif support == "partial" and tab.get("conditional") == "color_scale":
        ws.conditional_format(1, 1, nrow, ncol, {
            "type": "3_color_scale",
            "min_color": cs.get("surface", "#F2F2F2"),
            "mid_color": cs.get("pale", "#A8F0B8"),
            "max_color": primary})
    wb.close()
    return out_path


def render_all(chart_id, data, dna, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    paths = {}
    paths["png"] = render_png(chart_id, data, dna, os.path.join(out_dir, chart_id + ".png"))
    paths["html"] = render_html(chart_id, data, dna, os.path.join(out_dir, chart_id + ".html"))
    paths["xlsx"] = render_xlsx(chart_id, data, dna, os.path.join(out_dir, chart_id + ".xlsx"))
    return paths