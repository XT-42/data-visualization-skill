"""Standalone interactive HTML from prepared facts (no numerical transforms).

Plotly is imported only for numerical views. Information layouts use ordinary
accessible HTML tables, filters, details and tooltips and require no Plotly.
"""
from __future__ import annotations

from datetime import date, datetime
from html import escape
import json
import math
from pathlib import Path
import tempfile


_CHART_KINDS = frozenset({"bar", "barh", "stacked", "stacked_barh", "line",
                          "area", "bubble", "scatter", "donut"})


def _get(obj, key, default=None):
    return obj.get(key, default) if isinstance(obj, dict) else getattr(obj, key, default)


def _display(value):
    if value is None:
        return "—"
    if isinstance(value, (dict, list, tuple)):
        return json.dumps(value, ensure_ascii=False, default=str)
    if isinstance(value, (date, datetime)):
        return value.isoformat()
    return str(value)


def _safe_text(value):
    return escape(_display(value), quote=True)


def _number(value, field):
    if value is None:
        return None
    if isinstance(value, bool):
        raise ValueError(f"HTML numeric field {field!r} contains a boolean")
    try:
        number = float(value)
    except (ValueError, TypeError) as exc:
        raise ValueError(f"HTML numeric field {field!r} contains {value!r}") from exc
    if not math.isfinite(number):
        raise ValueError(f"HTML numeric field {field!r} must be finite")
    return number


def _json_script(value):
    # JSON in a script element must not let a data label terminate that element.
    return (json.dumps(value, ensure_ascii=False, allow_nan=False, default=str)
            .replace("&", "\\u0026").replace("<", "\\u003c")
            .replace(">", "\\u003e").replace("\u2028", "\\u2028")
            .replace("\u2029", "\\u2029"))


def _column(table, key):
    for column in _get(table, "columns", []):
        if _get(column, "key") == key:
            return column
    raise ValueError(f"Unknown HTML table column {key!r} in {_get(table, 'key')!r}")


def _values(table, key, numeric=False):
    _column(table, key)
    rows = _get(table, "rows", [])
    if numeric:
        return [_number(row.get(key), key) for row in rows]
    return [row.get(key) if isinstance(row.get(key), (int, float))
            and not isinstance(row.get(key), bool) else _safe_text(row.get(key)) for row in rows]


def _suffix(table, key):
    unit = _get(_column(table, key), "unit")
    return _safe_text(unit) if unit else ""


def _color(value, fallback):
    # Only hex colors are used in CSS; Plotly also accepts named colors but these
    # have no CSS interpolation path here. Reject malformed CSS rather than emit.
    import re
    if isinstance(value, str) and re.fullmatch(r"#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?", value):
        return value
    return fallback


def _theme_css(style):
    import re
    families = style.get("font_family") or ["Arial", "Microsoft YaHei", "sans-serif"]
    if isinstance(families, str):
        families = [families]
    safe_families = [str(name) for name in families if re.fullmatch(r"[\w .-]{1,80}", str(name))]
    font = ",".join('"' + name + '"' for name in safe_families) or "sans-serif"
    bg = _color(style.get("bg"), "#FFFFFF")
    text = _color(style.get("text"), "#1A1A1A")
    muted = _color(style.get("text_muted"), "#535353")
    card = _color(style.get("card_bg") or style.get("bg_card"), bg)
    return (f"body{{background:{bg};color:{text};font-family:{font}}}"
            f".view,.facts{{background:{bg};color:{text}}}th,tr:nth-child(even){{background:{card}}}"
            f"small,.filter-status,.source,.subtitle{{color:{muted}}}")


def _figure(view, table, style):
    kind = view["kind"]
    options = view.get("options") or {}
    category = view.get("category")
    series = view.get("series") or []
    if not category:
        raise ValueError(f"HTML {kind} view needs a category column")
    categories = _values(table, category)
    traces = []
    empty_annotations = []
    hidden = set(options.get("hidden_series") or [])
    widths = None
    positions = list(range(len(categories)))
    if options.get("variable_width"):
        width_key = options.get("width") or options.get("width_column") or "width"
        widths = _values(table, width_key, numeric=True)
        if any(value is None or value < 0 for value in widths) or not any(widths):
            raise ValueError("HTML variable-width bars need finite nonnegative prepared widths with a positive sum")
        positions, cursor = [], 0.0
        for width in widths:
            positions.append(cursor + width / 2)
            cursor += width
    colors = style.get("series") or ["#197A56", "#21BF61", "#7EF473", "#7A7A7A"]
    for index, definition in enumerate(series):
        value_key = definition["value"]
        if value_key in hidden or definition.get("name") in hidden:
            continue
        values = _values(table, value_key, numeric=True)
        color = _color(definition.get("color"), _color(colors[index % len(colors)], "#197A56"))
        name = _safe_text(definition.get("name", _get(_column(table, value_key), "label", value_key)))
        suffix = _suffix(table, value_key) or (_safe_text(options["unit"]) if options.get("unit") else "")
        trace = {"name": name, "customdata": categories}
        if kind in {"bar", "stacked", "barh", "stacked_barh"}:
            horizontal = kind in {"barh", "stacked_barh"}
            trace.update(type="bar", marker={"color": color},
                         x=values if horizontal else positions,
                         y=positions if horizontal else values,
                         orientation="h" if horizontal else "v")
            value_axis = "x" if horizontal else "y"
            trace["hovertemplate"] = "%{customdata}<br>" + name + ": %{such}".replace("such", value_axis) + suffix + "<extra></extra>"
            base_key = definition.get("base") or options.get("base") or ("offset" if options.get("range") else None)
            if base_key:
                trace["base"] = _values(table, base_key, numeric=True)
            if widths is not None:
                trace["width"] = widths
            if options.get("waterfall"):
                raw = _values(table, "raw_value", numeric=True)
                trace["customdata"] = [[label, value] for label, value in zip(categories, raw)]
                trace["hovertemplate"] = "%{customdata[0]}<br>Contribution: %{customdata[1]}" + suffix + "<extra></extra>"
        elif kind in {"line", "area"}:
            x_key = definition.get("x")
            trace.update(type="scatter", mode="lines+markers", x=_values(table, x_key) if x_key else categories,
                         y=values, line={"color": color}, marker={"color": color},
                         connectgaps=bool(options.get("connect_gaps", False)),
                         hovertemplate="%{customdata}<br>" + name + ": %{y}" + suffix + "<extra></extra>")
            if kind == "area":
                trace["fill"] = "tozeroy"
        elif kind in {"bubble", "scatter"}:
            x_key = definition.get("x") or options.get("x")
            if not x_key:
                raise ValueError(f"HTML {kind} view needs a numeric x column")
            marker = {"color": color, "size": 9}
            size_key = definition.get("size") or options.get("size")
            if size_key:
                sizes = _values(table, size_key, numeric=True)
                if any(size is not None and size < 0 for size in sizes):
                    raise ValueError("HTML bubble marker sizes cannot be negative")
                # Prepared sizes already encode the chart's area/diameter rule.
                # No log, normalization or squaring is performed by this backend.
                marker.update(size=sizes, sizemode=options.get("sizemode", "area"),
                              sizeref=options.get("sizeref", 1), sizemin=0)
            trace.update(type="scatter", mode="markers", x=_values(table, x_key, numeric=True),
                         y=values, marker=marker,
                         hovertemplate="%{customdata}<br>" + _safe_text(_get(_column(table, x_key), "label", x_key))
                         + ": %{x}" + _suffix(table, x_key) + "<br>" + name + ": %{y}" + suffix + "<extra></extra>")
            if options.get("y_ticktext"):
                trace["hovertemplate"] = "%{customdata}<br>" + name + ": %{x}" + (_suffix(table, x_key) or (_safe_text(options["unit"]) if options.get("unit") else "")) + "<extra></extra>"
        elif kind == "donut":
            if any(value is not None and value < 0 for value in values):
                raise ValueError("HTML doughnut values cannot be negative")
            trace.update(type="pie", labels=categories, values=values,
                         hole=options.get("hole", 0.58), sort=False,
                         textinfo="label+value", hovertemplate="%{label}<br>" + name + ": %{value}" + suffix + "<extra></extra>")
            if len(series) > 1:
                trace["domain"] = {"x": [index / len(series), (index + .94) / len(series)]}
            if not any(value is not None for value in values):
                empty_annotations.append({"text": "数据缺失 / No data", "showarrow": False,
                    "xref": "paper", "yref": "paper", "x": (index + .5) / len(series), "y": .5})
        else:
            raise ValueError(f"Unsupported HTML view kind {kind!r}")
        hover_fields = definition.get("hover_fields") or options.get("hover_fields")
        if hover_fields:
            for field in hover_fields:
                _column(table, field)
            trace["customdata"] = [[row.get(field) if row.get(field) is None or isinstance(row.get(field), (int, float))
                                   else _safe_text(row.get(field)) for field in hover_fields]
                                   for row in _get(table, "rows", [])]
            trace["hovertemplate"] = "<br>".join(
                _safe_text(_get(_column(table, field), "label", field)) + ": %{customdata[" + str(i) + "]}" + _suffix(table, field)
                for i, field in enumerate(hover_fields)) + "<extra></extra>"
        traces.append(trace)
    if not traces:
        raise ValueError(f"HTML {kind} view needs at least one series")
    font_family = style.get("font_family") or ["Arial", "Microsoft YaHei", "sans-serif"]
    if isinstance(font_family, (list, tuple)):
        font_family = ", ".join(str(value) for value in font_family)
    layout = {"title": {"text": _safe_text(view.get("title", "")), "x": .02},
              "paper_bgcolor": _color(style.get("bg"), "#FFFFFF"),
              "plot_bgcolor": _color(style.get("bg"), "#FFFFFF"),
              "font": {"family": str(font_family), "color": _color(style.get("text"), "#1A1A1A")},
              "height": int(options.get("height", 450)),
              "margin": {"l": 95, "r": 30, "t": 65, "b": 85},
              "showlegend": options.get("show_legend", len(series) > 1),
              "xaxis": {"title": {"text": _safe_text(options.get("x_title", ""))}, "automargin": True},
              "yaxis": {"title": {"text": _safe_text(options.get("y_title", ""))}, "automargin": True}}
    if empty_annotations:
        layout["annotations"] = empty_annotations
    if options.get("benchmark") is not None:
        benchmark = _number(options["benchmark"], "benchmark")
        horizontal = kind in {"barh", "stacked_barh"}
        layout["shapes"] = [{"type": "line", "xref": "x" if horizontal else "paper",
            "yref": "paper" if horizontal else "y", "x0": benchmark if horizontal else 0,
            "x1": benchmark if horizontal else 1, "y0": 0 if horizontal else benchmark,
            "y1": 1 if horizontal else benchmark,
            "line": {"color": _color(style.get("text_muted"), "#535353"), "dash": "dash"}}]
        if options.get("benchmark_label"):
            layout.setdefault("annotations", []).append({"text": _safe_text(options["benchmark_label"]),
                "showarrow": False, "xref": "x" if horizontal else "paper", "yref": "paper" if horizontal else "y",
                "x": benchmark if horizontal else 1, "y": 1 if horizontal else benchmark})
    if kind in {"bar", "barh", "stacked", "stacked_barh"}:
        layout["barmode"] = "relative" if kind.startswith("stacked") or options.get("diverging") else "group"
        axis = layout["yaxis" if kind in {"barh", "stacked_barh"} else "xaxis"]
        if widths is not None:
            axis.update(type="linear", tickmode="array", tickvals=positions, ticktext=categories)
            layout["bargap"] = 0
        else:
            axis.update(type="category", categoryorder="array", categoryarray=positions,
                        tickmode="array", tickvals=positions, ticktext=categories)
        if kind in {"barh", "stacked_barh"}:
            axis["autorange"] = "reversed"
    for axis_name in ("x", "y"):
        bounds = options.get(axis_name + "_range")
        if bounds is not None:
            if len(bounds) != 2 or any(not math.isfinite(float(v)) for v in bounds):
                raise ValueError(f"HTML {axis_name}_range must contain two finite numbers")
            layout[axis_name + "axis"]["range"] = list(bounds)
    for axis_name in ("x", "y"):
        if options.get(axis_name + "_tickvals") is not None:
            labels = options.get(axis_name + "_ticktext", options[axis_name + "_tickvals"])
            if len(labels) != len(options[axis_name + "_tickvals"]):
                raise ValueError(f"HTML {axis_name} tick positions and labels must have equal length")
            layout[axis_name + "axis"].update(tickmode="array", tickvals=options[axis_name + "_tickvals"],
                                             ticktext=[_safe_text(value) for value in labels])
    return {"data": traces, "layout": layout,
            "config": {"responsive": True, "displaylogo": False,
                       "toImageButtonOptions": {"format": "svg"}}}


def _table_markup(table, index, *, expanded=False, options=None, style=None):
    options, style = options or {}, style or {}
    columns = [column for column in _get(table, "columns", []) if not str(_get(column, "key")).startswith("_")]
    rows = _get(table, "rows", [])
    heading = _safe_text(_get(table, "key", f"Data {index + 1}"))
    labels = options.get("column_labels") or {}
    headers = "".join("<th scope=\"col\">" + _safe_text(labels.get(_get(c, "key"), _get(c, "label", _get(c, "key"))))
                      + (" <small>" + _safe_text(_get(c, "unit")) + "</small>" if _get(c, "unit") else "")
                      + "</th>" for c in columns)
    body = []
    for row in rows:
        cells = []
        for column in columns:
            value = row.get(_get(column, "key"))
            text = _safe_text(value)
            if isinstance(value, (dict, list, tuple)) or len(_display(value)) > 120:
                cells.append("<td><details class=\"cell-detail\"><summary>查看内容 / Expand</summary><pre>" + text + "</pre></details></td>")
            else:
                cell_style = ""
                if options.get("heatmap") and _get(column, "key") in labels and value is not None:
                    color = _color(style.get("pale_green"), "#A8F0B8") if value else _color(style.get("warm_gray3"), "#DFD7CD")
                    cell_style = ' style="background:' + color + ';color:#1A1A1A"'
                cells.append('<td' + cell_style + ' title="' + text + '">' + text + "</td>")
        body.append("<tr>" + "".join(cells) + "</tr>")
    return (f'<details class="facts"{" open" if expanded else ""}><summary>{heading} · {len(rows)} 行 / rows</summary>'
            f'<label>筛选 / Filter <input type="search" data-filter="facts-{index}" placeholder="输入关键词 / Search text"></label>'
            f'<button type="button" data-expand="facts-{index}">展开全部 / Expand all</button>'
            f'<span role="status" class="filter-status" id="status-{index}">{len(rows)} / {len(rows)}</span>'
            f'<div class="table-scroll"><table id="facts-{index}" data-total="{len(rows)}"><thead><tr>{headers}</tr></thead>'
            f'<tbody>{"".join(body)}</tbody></table></div></details>')


_CSS = """
body{margin:0;background:#f4f5f4;color:#1a1a1a;font-family:Arial,'Microsoft YaHei',sans-serif}
main{max-width:1400px;margin:24px auto;padding:0 22px}h1{font-size:26px;margin-bottom:8px}
.subtitle,.source{white-space:pre-wrap;color:#535353;line-height:1.6}.view,.facts{background:white;border:1px solid #ddd;border-radius:6px;padding:16px;margin:20px 0}
.plot{min-height:320px}.table-scroll{overflow:auto;max-height:70vh}table{border-collapse:collapse;width:100%;font-size:14px}th,td{border-bottom:1px solid #ddd;padding:10px;text-align:left;vertical-align:top}th{background:#e6f2ea;position:sticky;top:0}tr:nth-child(even){background:#f7faf8}small{font-weight:normal;color:#535353}summary{cursor:pointer;font-weight:bold;padding:8px 0}input,button{font:inherit;padding:8px;margin:8px 8px 12px 0;max-width:85%}pre{white-space:pre-wrap;overflow-wrap:anywhere;max-width:75ch;margin:8px 0}.filter-status{color:#535353;font-size:13px}.notices{padding:12px 20px;background:#fff7dd}.source{margin:24px 0}.error{color:#a00000;padding:12px}
"""

_INTERACTIONS = """
document.querySelectorAll('[data-filter]').forEach(function(input){
  input.addEventListener('input',function(){
    var table=document.getElementById(input.dataset.filter),needle=input.value.toLocaleLowerCase(),shown=0;
    table.querySelectorAll('tbody tr').forEach(function(row){var yes=row.textContent.toLocaleLowerCase().includes(needle);row.hidden=!yes;if(yes)shown++;});
    table.closest('.facts').querySelector('[role=status]').textContent=shown+' / '+table.dataset.total;
  });
});
document.querySelectorAll('[data-expand]').forEach(function(button){
  button.addEventListener('click',function(){var table=document.getElementById(button.dataset.expand);var expand=button.dataset.open!=='true';table.querySelectorAll('details').forEach(function(item){item.open=expand;});button.dataset.open=String(expand);button.textContent=expand?'折叠全部 / Collapse all':'展开全部 / Expand all';});
});
document.querySelectorAll('script[data-plot]').forEach(function(node){
  var fig=JSON.parse(node.textContent),target=document.getElementById(node.dataset.plot);
  Plotly.newPlot(target,fig.data,fig.layout,fig.config).catch(function(){target.textContent='图表绘制失败 / Plot rendering failed';target.classList.add('error');});
});
"""


def render_html(chart, path: Path, *, offline=True):
    """Render every prepared view and all fact tables into one standalone file.

    All supported chart kinds consume shared DataTable columns. Unsupported
    kinds, missing tables and optional dependencies raise actionable errors;
    this function never silently substitutes a screenshot or another format.
    """
    views = _get(chart, "views", [])
    tables = _get(chart, "tables", [])
    style = _get(chart, "style", {}) or {}
    warnings = list(_get(chart, "warnings", []) or [])
    if not views:
        raise ValueError("HTML rendering requires at least one prepared view")
    table_by_key = {_get(table, "key"): table for table in tables}
    if len(table_by_key) != len(tables):
        raise ValueError("HTML fact table keys must be unique")
    numeric_views = [view for view in views if view.get("kind") in _CHART_KINDS]
    unsupported = [view.get("kind") for view in views if view.get("kind") not in _CHART_KINDS | {"table"}]
    if unsupported:
        raise ValueError(f"Unsupported HTML view kinds: {unsupported}; prepare a supported semantic view")
    for view in views:
        warnings.extend(str(item) for item in (view.get("options") or {}).get("warnings", []))
    bundle = ""
    if numeric_views:
        try:
            from plotly.offline import get_plotlyjs
        except ImportError as exc:
            raise ImportError("Interactive HTML charts require optional dependency Plotly. Install with: pip install -r requirements-html.txt (or pip install plotly).") from exc
        bundle = "<script>" + get_plotlyjs() + "</script>"
    title = style.get("title") or _get(chart, "chart_id", "Chart")
    pieces = ['<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">',
              '<meta name="viewport" content="width=device-width, initial-scale=1">',
              "<title>" + _safe_text(title) + "</title><style>" + _CSS + _theme_css(style) + "</style></head><body><main>",
              "<h1>" + _safe_text(title) + "</h1>"]
    if style.get("subtitle"):
        pieces.append('<p class="subtitle">' + _safe_text(style["subtitle"]) + "</p>")
    if warnings:
        pieces.append('<ul class="notices">' + "".join("<li>" + _safe_text(w) + "</li>" for w in warnings) + "</ul>")
    seen_tables = set()
    for index, view in enumerate(views):
        key = view.get("table")
        if key not in table_by_key:
            raise ValueError(f"HTML view {index} references missing table {key!r}")
        table = table_by_key[key]
        if view["kind"] == "table":
            pieces.append(_table_markup(table, index, expanded=True, options=view.get("options"), style=style))
            seen_tables.add(key)
        else:
            fig = _figure(view, table, style)
            pieces.append(f'<section class="view" aria-label="{_safe_text(view.get("title", key))}"><div class="plot" id="plot-{index}"></div>'
                          f'<script type="application/json" data-plot="plot-{index}">{_json_script(fig)}</script></section>')
    for offset, table in enumerate(tables, start=len(views)):
        if _get(table, "key") not in seen_tables:
            pieces.append(_table_markup(table, offset, style=style))
    source = style.get("source") or (_get(chart, "data", {}) or {}).get("_source")
    if source:
        pieces.append('<p class="source">' + _safe_text(source) + "</p>")
    pieces.extend(["</main>", bundle, "<script>" + _INTERACTIONS + "</script></body></html>"])
    # Both modes are self-contained. online/CDN delivery is deliberately not
    # required for correctness and never silently selected for a smaller file.
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=destination.parent,
                                         prefix=".chartlib-html-", suffix=".tmp", delete=False) as stream:
            temporary = Path(stream.name)
            stream.write("".join(pieces))
        temporary.replace(destination)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()
    adapted = any(view['kind'] == 'table' for view in views) or bool(_get(chart, 'warnings', []))
    return {"level": "approximated" if adapted else "native", "kind": "html", "warnings": warnings,
            "details": {"path": str(destination), "offline": True, "views": len(views),
                        "numeric_views": len(numeric_views), "tables": len(tables),
                        "layout_fidelity": "semantic interactive layout; original report decorations may be adapted as disclosed in warnings",
                        "interaction": "data hover/zoom and fact-table search/expand" if numeric_views else "fact-table search/expand/tooltips"}}
