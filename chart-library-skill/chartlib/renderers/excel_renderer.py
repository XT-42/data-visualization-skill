"""Editable Excel outputs from prepared facts; no chart-data transformations here.

Excel/WPS recalculation and dynamic-name compatibility require client acceptance
testing. Reading the resulting OOXML is only a structural check.
"""
from __future__ import annotations

import json
import copy
import math
import re
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.comments import Comment
from openpyxl.chart import (AreaChart, BarChart, BubbleChart, DoughnutChart,
                            LineChart, ScatterChart)
from openpyxl.chart.data_source import AxDataSource, NumDataSource, NumRef, StrRef
from openpyxl.chart.label import DataLabelList
from openpyxl.chart.legend import Legend
from openpyxl.chart.marker import Marker
from openpyxl.chart.series import Series, SeriesLabel, XYSeries
from openpyxl.chart.text import RichText, Text
from openpyxl.chart.title import Title
from openpyxl.drawing.line import LineProperties
from openpyxl.drawing.text import (CharacterProperties, Font as DrawingFont,
                                  Paragraph, ParagraphProperties)
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter, quote_sheetname
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.workbook.properties import CalcProperties
from openpyxl.worksheet.table import Table, TableStyleInfo


_KINDS = {'bar', 'barh', 'stacked', 'stacked_barh', 'line', 'area',
          'bubble', 'scatter', 'donut', 'table'}
_PALETTE = ['008450', '21BF61', 'A8D8BF', '496A81', 'A97CDD', 'D9D9D9']
_CLIENT_WARNING = ('Client acceptance is input- and application-specific: verify named-range expansion, '
                   'recalculation, fonts and layout in your Excel/WPS version. '
                   'Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md; '
                   'OOXML validation alone is not a client compatibility result.')


def _get(obj, key, default=None):
    return obj.get(key, default) if isinstance(obj, dict) else getattr(obj, key, default)


def _literal(cell, value):
    """User labels are text, never worksheet formula injection."""
    if isinstance(value, (dict, list, tuple)):
        value = json.dumps(value, ensure_ascii=False, allow_nan=False)
    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError(f'{cell.coordinate}: non-finite number must be normalized upstream')
    if isinstance(value, str) and len(value) > 32767:
        raise ValueError(f'{cell.coordinate}: text exceeds Excel 32767-character limit')
    cell.value = value
    if isinstance(value, str):
        cell.data_type = 's'


def _color(value, fallback):
    value = str(value or '').lstrip('#')
    if not value:
        return fallback
    named = {'black': '000000', 'white': 'FFFFFF', 'red': 'FF0000', 'green': '008000',
             'blue': '0000FF', 'yellow': 'FFFF00', 'gray': '808080', 'grey': '808080',
             'orange': 'FFA500', 'purple': '800080', 'transparent': fallback}
    value = named.get(value.lower(), value)
    if re.fullmatch('[0-9a-fA-F]{3}', value):
        value = ''.join(c * 2 for c in value)
    if not re.fullmatch('[0-9a-fA-F]{6}', value):
        raise ValueError(f'Excel color {value!r} must be HEX RGB or a supported basic color name')
    return value.upper()


def _font(style):
    value = style.get('font_family', 'Microsoft YaHei')
    if isinstance(value, (tuple, list)):
        # Excel cells accept one face, not a CSS/Matplotlib font stack. Prefer a
        # declared CJK face; installation and glyph coverage remain client checks.
        for name in value:
            if any(token in str(name).lower() for token in ('yahei', 'simhei', 'simsun', 'cjk', 'source han', '微软雅黑', '黑体', '宋体')):
                return str(name)
        return str(value[0]) if value else 'Microsoft YaHei'
    return str(value)


def _palette(style):
    colors = style.get('series')
    if isinstance(colors, dict):
        colors = list(colors.values())
    return colors if isinstance(colors, (list, tuple)) and colors else _PALETTE


def _rich(style, size=11):
    props = CharacterProperties(latin=DrawingFont(typeface=_font(style)), sz=int(size * 100))
    return RichText(p=[Paragraph(pPr=ParagraphProperties(defRPr=props))])


def _display_format(col):
    unit, dtype = _get(col, 'unit'), _get(col, 'dtype', 'string')
    if unit in ('fraction', 'ratio', 'percent_fraction'):
        return '0.0%'
    if unit in ('%', 'percent', 'percentage_points'):
        return '0.0"%"'
    if dtype in ('integer', 'int'):
        return '#,##0;[Red]-#,##0'
    if dtype in ('number', 'float', 'numeric'):
        return '#,##0.00;[Red]-#,##0.00'
    return 'General'


def _validate(charts, capacity):
    if isinstance(capacity, bool) or not isinstance(capacity, int) or not 1 <= capacity <= 1048575:
        raise ValueError('capacity must be an integer between 1 and 1048575 data rows')
    if not charts:
        raise ValueError('charts must contain at least one PreparedChart')
    for chart in charts:
        tables = {t.key: t for t in chart.tables}
        if len(tables) != len(chart.tables):
            raise ValueError(f'{chart.chart_id}: duplicate table keys')
        if not chart.views:
            raise ValueError(f'{chart.chart_id}: no prepared views')
        for table in chart.tables:
            keys = [_get(c, 'key') for c in table.columns]
            if not keys or len(keys) != len(set(keys)) or len(keys) > 16384:
                raise ValueError(f'{chart.chart_id}/{table.key}: invalid columns')
            if len(table.rows) > capacity:
                raise ValueError(f'{chart.chart_id}/{table.key}: {len(table.rows)} rows exceed capacity {capacity}')
            unknown = set(table.formulas) - set(keys)
            if unknown:
                raise ValueError(f'{chart.chart_id}/{table.key}: formulas refer to unknown columns {unknown}')
        for view in chart.views:
            kind = view.get('kind')
            if kind not in _KINDS:
                raise ValueError(f'{chart.chart_id}: unsupported prepared view kind {kind!r}; no silent fallback')
            if view.get('table') not in tables:
                raise ValueError(f'{chart.chart_id}: view refers to missing table {view.get("table")!r}')
            keys = {_get(c, 'key') for c in tables[view['table']].columns}
            if kind != 'table' and not view.get('series'):
                raise ValueError(f'{chart.chart_id}: {kind} view has no series')
            for series in view.get('series', []):
                for role in ('value', 'x', 'size'):
                    if series.get(role) and series[role] not in keys:
                        raise ValueError(f'{chart.chart_id}: unknown {role} column {series[role]}')
                if kind in ('bubble', 'scatter') and not series.get('x'):
                    raise ValueError(f'{chart.chart_id}: {kind} requires an explicit x column')
                if kind == 'bubble' and not series.get('size'):
                    raise ValueError(f'{chart.chart_id}: bubble requires prepared area/size column')
            if kind not in ('table', 'bubble', 'scatter') and view.get('category') not in keys:
                raise ValueError(f'{chart.chart_id}: unknown category column')


def _key_column(table, views):
    """A continuous raw key is required for bounded COUNTA dynamic names."""
    candidates = [v.get('category') for v in views if v.get('table') == table.key]
    candidates += [_get(c, 'key') for c in table.columns]
    for key in candidates:
        cell_formulas = _get(table, 'cell_formulas', {})
        if not key or key in table.formulas or any(key in entry for entry in cell_formulas.values()):
            continue
        vals = [row.get(key) for row in table.rows]
        if all(v is not None and v != '' for v in vals):
            return key
    raise ValueError(f'{table.key}: no nonblank raw key column for dynamic range; add an explicit row key upstream')


def _write_table(wb, table, views, number, capacity, style):
    name = '数据' if number == 1 else f'数据_{number:02}'
    ws = wb.create_sheet(name)
    ws.freeze_panes = 'A2'
    ws.sheet_view.showGridLines = False
    columns = {_get(c, 'key'): get_column_letter(i) for i, c in enumerate(table.columns, 1)}
    key = _key_column(table, views)
    key_letter = columns[key]
    end = capacity + 1
    labels = []
    for i, col in enumerate(table.columns, 1):
        label = str(_get(col, 'label') or _get(col, 'key'))
        # Excel tables require distinct string headings even when public labels repeat.
        if label in labels:
            label += f' [{_get(col, "key")}]'
        labels.append(label)
        _literal(ws.cell(1, i), label)
        ws.cell(1, i).font = Font(name=_font(style), bold=True, color='FFFFFF')
        ws.cell(1, i).fill = PatternFill('solid', fgColor=_color(style.get('green_dark'), '008450'))
        ws.cell(1, i).comment = Comment(
            f'字段: {_get(col,"key")}\n类型: {_get(col,"dtype","string")}\n'
            f'单位: {_get(col,"unit") or "无"}\n'
            f'示例: {str(table.rows[0].get(_get(col,"key")))[:250] if table.rows else "空"}\n'
            f'{"派生公式列；不要覆盖" if _get(col,"key") in table.formulas else "原始数据列；可编辑"}', 'chartlib')
        ws.column_dimensions[get_column_letter(i)].width = min(46, max(14, len(label) + 4))
    for rownum, row in enumerate(table.rows, 2):
        for i, col in enumerate(table.columns, 1):
            _literal(ws.cell(rownum, i), row.get(_get(col, 'key')))
            ws.cell(rownum, i).number_format = _display_format(col)
            ws.cell(rownum, i).font = Font(name=_font(style), size=11)
    cell_formulas = _get(table, 'cell_formulas', {})
    if table.formulas or cell_formulas:
        from chartlib.transforms import excel_formula
        for key_derived, recipe in table.formulas.items():
            colnum = list(columns).index(key_derived) + 1
            for rownum in range(2, end + 1):
                expression = excel_formula(recipe, rownum, columns, 2, end, name)
                if not isinstance(expression, str) or not expression:
                    raise ValueError(f'{table.key}.{key_derived}: formula compiler returned no formula')
                expression = expression.lstrip('=')
                ws.cell(rownum, colnum, f'=IF(${key_letter}{rownum}="","",{expression})')
                ws.cell(rownum, colnum).number_format = _display_format(table.columns[colnum - 1])
        for index, per_column in cell_formulas.items():
            rownum = int(index) + 2
            if not 2 <= rownum <= len(table.rows) + 1:
                raise ValueError(f'{table.key}: cell formula row outside populated data')
            for column_key, recipe in per_column.items():
                if column_key not in columns:
                    raise ValueError(f'{table.key}: cell formula column {column_key!r} does not exist')
                colnum = list(columns).index(column_key) + 1
                expression = excel_formula(recipe, rownum, columns, 2, end, name).lstrip('=')
                ws.cell(rownum, colnum, f'=IF(${key_letter}{rownum}="","",{expression})')
                ws.cell(rownum, colnum).number_format = _display_format(table.columns[colnum - 1])
    table_end = max(2, len(table.rows) + 1)
    excel_table = Table(displayName=f'CLTable_{number}', ref=f'A1:{get_column_letter(len(columns))}{table_end}')
    excel_table.tableStyleInfo = TableStyleInfo(name='TableStyleMedium4', showRowStripes=True)
    ws.add_table(excel_table)
    names = {}
    for index, (column_key, letter) in enumerate(columns.items(), 1):
        range_name = f'CL_{number}_{index}'
        # The raw key alone controls row count. Derived formulas returning "" are never counted.
        sheet = quote_sheetname(name)
        formula = (f'{sheet}!${letter}$2:INDEX({sheet}!${letter}$2:${letter}${end},'
                   f'MAX(1,COUNTA({sheet}!${key_letter}$2:${key_letter}${end})))')
        wb.defined_names.add(DefinedName(range_name, attr_text=formula))
        names[column_key] = range_name
    return {'sheet': name, 'columns': columns, 'names': names, 'key': key,
            'capacity': capacity, 'initial_rows': len(table.rows), 'table_name': excel_table.displayName}


def _values(binding, key):
    return NumDataSource(numRef=NumRef(f=_name_ref(binding, key)))


def _name_ref(binding, key):
    # Bare names pass XML parsing but Excel removes the series on open.
    # A sheet-qualified global name survives both opening and Save As.
    return quote_sheetname(binding['sheet']) + '!' + binding['names'][key]


def _series(view, binding, kind, style):
    result = []
    definitions = (view.get('options') or {}).get('excel_series', view['series'])
    for index, definition in enumerate(definitions):
        label = SeriesLabel(v=str(definition.get('name', definition['value'])))
        if kind in ('bubble', 'scatter'):
            item = XYSeries(idx=index, order=index, tx=label,
                            xVal=AxDataSource(numRef=NumRef(f=_name_ref(binding, definition['x']))),
                            yVal=_values(binding, definition['value']))
            if kind == 'bubble':
                item.bubbleSize = _values(binding, definition['size'])
        else:
            item = Series(idx=index, order=index, tx=label,
                          val=_values(binding, definition['value']),
                          cat=AxDataSource(strRef=StrRef(f=_name_ref(binding, view['category']))))
        palette = _palette(style)
        color = _color(definition.get('color') or palette[index % len(palette)], _PALETTE[index % len(_PALETTE)])
        item.graphicalProperties.solidFill = color
        item.graphicalProperties.line.solidFill = color
        if kind == 'scatter':
            item.marker = Marker(symbol='circle', size=7)
            item.marker.graphicalProperties.solidFill = color
            item.marker.graphicalProperties.line.solidFill = color
            if not (view.get('options') or {}).get('connect'):
                item.graphicalProperties.line.solidFill = None
                item.graphicalProperties.line.noFill = True
        hidden = (view.get('options') or {}).get('hidden_series', [])
        if definition.get('hidden') or definition.get('role') in ('offset', 'base') or definition['value'] in hidden:
            item.graphicalProperties.solidFill = None
            item.graphicalProperties.noFill = True
            item.graphicalProperties.line.solidFill = None
            item.graphicalProperties.line.noFill = True
        result.append(item)
    return result


def _chart(view, binding, wb, params, style):
    kind = view['kind']
    opts = view.get('options') or {}
    if kind in ('bar', 'barh', 'stacked', 'stacked_barh'):
        chart = BarChart()
        chart.type = 'bar' if kind in ('barh', 'stacked_barh') else 'col'
        if kind.startswith('stacked'):
            chart.grouping = 'percentStacked' if opts.get('percent') or opts.get('normalize') or opts.get('normalized') else 'stacked'
            chart.overlap = 100
        chart.gapWidth = int(opts.get('gap_width', 80))
    elif kind == 'line':
        chart = LineChart()
    elif kind == 'area':
        chart = AreaChart()
        chart.grouping = 'stacked' if opts.get('stacked') else 'standard'
    elif kind == 'donut':
        chart = DoughnutChart()
        chart.holeSize = int(opts.get('hole_size', 58))
    elif kind == 'bubble':
        chart = BubbleChart()
        chart.bubbleScale = int(opts.get('bubble_scale', 70))
        chart.sizeRepresents = 'area'
    else:
        chart = ScatterChart()
        chart.scatterStyle = 'lineMarker' if opts.get('connect') else 'marker'
    chart.series = _series(view, binding, kind, style)
    chart.width = float(opts.get('excel_width', 24))
    chart.height = float(opts.get('excel_height', 12))
    if not 1 <= chart.width <= 100 or not 1 <= chart.height <= 100:
        raise ValueError('Excel chart dimensions must be between 1 and 100 cm')
    chart.display_blanks = 'span' if opts.get('connect_gaps') else 'gap'
    chart.visible_cells_only = False
    chart.legend = Legend(legendPos='b') if opts.get('legend', len(chart.series) > 1) else None
    if chart.legend:
        chart.legend.txPr = _rich(style)
    title = str(view.get('title') or style.get('title') or 'Chart')
    row = params.max_row + 1
    params.append(['图表标题', title, '可直接修改；图表标题引用此单元格'])
    _literal(params.cell(row, 2), title)
    chart.title = Title(tx=Text(strRef=StrRef(f=f'{quote_sheetname(params.title)}!$B${row}')),
                        txPr=_rich(style, 16))
    for axis_name in ('x_axis', 'y_axis'):
        axis = getattr(chart, axis_name, None)
        if axis is not None:
            axis.txPr = _rich(style)
            title_key = 'x_title' if axis_name == 'x_axis' else 'y_title'
            if opts.get(title_key):
                axis.title = str(opts[title_key])
            limits = opts.get('x_range' if axis_name == 'x_axis' else 'y_range')
            if limits and len(limits) == 2:
                axis.scaling.min, axis.scaling.max = limits
    if hasattr(chart, 'y_axis') and opts.get('unit') == '%':
        chart.y_axis.numFmt = '0.0%' if opts.get('normalized') else '0.0"%"'
    if opts.get('data_labels'):
        chart.dataLabels = DataLabelList(showVal=True)
    return chart, row


def _worksheet_view(ws, table, binding, style, start, title):
    """A real editable table with cell links, not an image masquerading as chart."""
    _literal(ws.cell(start, 1), title)
    ws.cell(start, 1).font = Font(name=_font(style), size=16, bold=True)
    ws.cell(start + 1, 1, '可编辑工作表布局（非原生统计图）；输入数据在 ' + binding['sheet'])
    for colnum, col in enumerate(table.columns, 1):
        _literal(ws.cell(start + 2, colnum), _get(col, 'label', _get(col, 'key')))
        ws.cell(start + 2, colnum).font = Font(name=_font(style), bold=True, color='FFFFFF')
        ws.cell(start + 2, colnum).fill = PatternFill('solid', fgColor='008450')
        ws.column_dimensions[get_column_letter(colnum)].width = 25
    for rownum, row in enumerate(table.rows, start + 3):
        source_row = rownum - start - 1
        for colnum, col in enumerate(table.columns, 1):
            letter = get_column_letter(colnum)
            reference = f'{quote_sheetname(binding["sheet"])}!{letter}{source_row}'
            ws.cell(rownum, colnum, f'=IF({reference}="","",{reference})')
            ws.cell(rownum, colnum).alignment = Alignment(wrap_text=True, vertical='top')
            ws.cell(rownum, colnum).font = Font(name=_font(style), size=11)
            ws.cell(rownum, colnum).number_format = _display_format(col)
            ws.cell(rownum, colnum).fill = PatternFill('solid', fgColor='F0F7F3' if (rownum - start) % 2 else 'FFFFFF')
        ws.row_dimensions[rownum].height = 42
    return start + max(len(table.rows), 1) + 5


def render_workbook(charts, path, *, capacity=10000):
    """Write a new workbook; never modify an input workbook. Return actual outcomes."""
    charts = list(charts)
    _validate(charts, capacity)
    wb = Workbook()
    wb.remove(wb.active)
    canvas = wb.create_sheet('图表')
    notes = wb.create_sheet('说明')
    params = wb.create_sheet('参数')
    meta = wb.create_sheet('_chartlib_meta')
    meta.sheet_state = 'veryHidden'
    wb.calculation = CalcProperties(calcId=191029, fullCalcOnLoad=True, forceFullCalc=True)
    for ws in (canvas, notes, params):
        ws.sheet_view.showGridLines = False
        ws.freeze_panes = 'A2'
    notes.append(['项目', '说明'])
    notes.append(['动态范围', f'每张数据表独立工作表；连续非空主键；最多 {capacity} 行。向空行追加/删除尾部记录；不要在中间留空键。超过容量必须重新导出。'])
    notes.append(['工作表Table', 'Table仅初始数据范围；图表实际绑定独立有界命名区域。追加时无需依赖Table自动扩展。'])
    notes.append(['公式缓存', 'openpyxl不计算公式或生成缓存；首次打开请在Excel/WPS中自动重算并保存。data_only读取缓存前须实际计算。'])
    notes.append(['客户端验证', _CLIENT_WARNING])
    notes.append(['样式参数', '标题绑定参数单元格，可直接修改；主题颜色、字体、尺寸变更需重新生成。'])
    params.append(['参数', '值', '编辑说明'])
    outcomes, metadata, number, cursor = [], [], 0, 2
    for chart_no, prepared in enumerate(charts, 1):
        notes.append([prepared.chart_id + ' 字段及原接口说明', prepared.spec.get('legacy_docstring', '')])
        parameter_cells = {}
        for token in ('theme', 'font_family', 'font_title', 'font_label', 'font_tick', 'dpi',
                      'green_dark', 'green_bright', 'text', 'bg'):
            if token in prepared.style:
                row = params.max_row + 1
                params.append([prepared.chart_id + ':' + token, '', '修改后使用refresh_workbook重新生成'])
                _literal(params.cell(row, 2), prepared.style[token])
                parameter_cells[token] = f'B{row}'
        bindings = {}
        for table in prepared.tables:
            number += 1
            bindings[table.key] = _write_table(wb, table, prepared.views, number, capacity, prepared.style)
            notes.append([f'{chart_no}:{prepared.chart_id}/{table.key}', json.dumps(bindings[table.key], ensure_ascii=False)])
            for col in table.columns:
                notes.append([_get(col, 'label', _get(col, 'key')),
                              f'字段 {_get(col,"key")}；类型 {_get(col,"dtype","string")}；单位 {_get(col,"unit") or "无"}'])
        warnings = list(prepared.warnings) + [_CLIENT_WARNING]
        view_results = []
        for view_no, view in enumerate(prepared.views, 1):
            binding = bindings[view['table']]
            table = next(t for t in prepared.tables if t.key == view['table'])
            if view['kind'] == 'table':
                cursor = _worksheet_view(canvas, table, binding, prepared.style, cursor,
                                         view.get('title') or prepared.chart_id)
                view_results.append({'level': 'approximated', 'kind': 'worksheet', 'table': view['table']})
                warnings.append('Information-layout view uses editable linked worksheet cells; it is not an Excel chart object. Appended rows require regenerating this presentation layout; source table remains editable.')
            else:
                obj, title_row = _chart(view, binding, wb, params, prepared.style)
                canvas.add_chart(obj, f'A{cursor}')
                cursor += math.ceil(obj.height * 72 / 2.54 / 15) + 4
                approximated = bool((view.get('options') or {}).get('approximated'))
                if prepared.chart_id.split('_')[0] in ('c01', 'c04', 'c05', 'c07', 'c08', 'c09', 'c10', 'c11', 'c16', 'c17', 'c19', 'c20', 'c21', 'c22', 'c23', 'c24', 'c25', 'c26', 'c28', 'c31', 'c32', 'c33', 'c34', 'c35', 'c37', 'c38'):
                    approximated = True
                view_results.append({'level': 'approximated' if approximated else 'native', 'kind': 'chart',
                                     'table': view['table'], 'title_cell': f'参数!B{title_row}',
                                     'initial_title': params.cell(title_row,2).value})
            if cursor > 1048500:
                raise ValueError('Presentation worksheet exceeds Excel row limit; split into multiple workbooks')
        has_worksheet = any(v['kind'] == 'worksheet' for v in view_results)
        level = 'approximated' if has_worksheet or any(v['level'] != 'native' for v in view_results) else 'native'
        if level == 'approximated':
            warnings.append('Prepared numerical values are preserved; custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.')
        outcome = {'level': level, 'kind': 'worksheet' if all(v['kind'] == 'worksheet' for v in view_results) else 'chart',
                   'warnings': list(dict.fromkeys(warnings)), 'details': {'chart_id': prepared.chart_id,
                   'views': view_results, 'tables': bindings, 'capacity': capacity}}
        outcomes.append(outcome)
        initial_tables = {table.key: {'rows': table.rows, 'formulas': list(table.formulas),
                           'cell_formulas': {str(k): list(v) for k, v in _get(table, 'cell_formulas', {}).items()},
                           'source_paths': _get(table, 'source_paths', None)} for table in prepared.tables}
        metadata.append({'chart_id': prepared.chart_id, 'tables': bindings, 'views': view_results,
                         'capacity': capacity, 'source_data': prepared.data, 'style': prepared.style,
                         'initial_tables': initial_tables, 'parameter_cells': parameter_cells})
        notes.append([prepared.chart_id + ' 支持等级', level + '/' + outcome['kind']])
        for warning in outcome['warnings']:
            notes.append([prepared.chart_id + ' 已知边界', warning])
    # One JSON record per metadata chunk prevents Excel's per-cell text truncation.
    meta.append(['chartlib metadata v2', 'JSON chunks concatenate in row order'])
    payload = json.dumps({'version': 2, 'charts': metadata}, ensure_ascii=False, allow_nan=False, default=str)
    for i in range(0, len(payload), 30000):
        _literal(meta.cell(2 + i // 30000, 1), payload[i:i + 30000])
    for ws in (notes, params):
        ws.column_dimensions['A'].width = 30
        ws.column_dimensions['B'].width = 100
        ws.column_dimensions['C'].width = 65
        for row in ws:
            for cell in row:
                cell.alignment = Alignment(wrap_text=True, vertical='top')
                cell.font = Font(name='Microsoft YaHei', size=11)
    # Keep the required primary data sheet first without overlapping multi-table growth.
    wb._sheets.sort(key=lambda ws: (0 if ws.title == '数据' else 1 if ws.title == '图表' else
                                   2 if ws.title.startswith('数据_') else 3 if ws.title == '说明' else
                                   4 if ws.title == '参数' else 5))
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_name(target.stem + '.writing.xlsx')
    try:
        wb.save(temporary)
        temporary.replace(target)
    finally:
        if temporary.exists():
            temporary.unlink()
    return outcomes


def _json_pointer_set(data, pointer, value):
    if not isinstance(pointer, str) or not pointer.startswith('/'):
        raise ValueError('source_paths must contain absolute JSON pointers')
    keys = [part.replace('~1', '/').replace('~0', '~') for part in pointer[1:].split('/')]
    node = data
    for key in keys[:-1]:
        node = node[int(key)] if isinstance(node, list) else node[key]
    last = int(keys[-1]) if isinstance(node, list) else keys[-1]
    node[last] = value


def read_requests(source):
    """Recover edits only where source provenance makes inverse mapping unambiguous.

    Native chart value edits do not require this helper. Refresh is for regenerated
    style/layout. Flattened tables without JSON-pointer provenance cannot safely be
    inverted into nested legacy structures after data edits; reject instead of
    silently restoring the old embedded source snapshot.
    """
    wb = load_workbook(source, data_only=False)
    cached = load_workbook(source, data_only=True)
    try:
        if '_chartlib_meta' not in wb:
            raise ValueError('Workbook has no chartlib refresh metadata')
        ws = wb['_chartlib_meta']
        metadata = json.loads(''.join(str(ws.cell(i, 1).value or '') for i in range(2, ws.max_row + 1)))
        if metadata.get('version') != 2:
            raise ValueError('Unsupported chartlib refresh metadata version')
        result = []
        for item in metadata['charts']:
            data, style = copy.deepcopy(item['source_data']), dict(item['style'])
            for table_key, binding in item['tables'].items():
                sheet = wb[binding['sheet']]
                snapshot = item['initial_tables'][table_key]
                key_col = binding['columns'][binding['key']]
                cap = binding['capacity']
                keys = [sheet[f'{key_col}{row}'].value for row in range(2, cap + 2)]
                nonempty = [i for i, key in enumerate(keys) if key is not None and key != '']
                if nonempty and nonempty != list(range(nonempty[-1] + 1)):
                    raise ValueError(f'{sheet.title}: raw key must be continuous, without gaps')
                count = len(nonempty)
                for row in range(cap + 2, sheet.max_row + 1):
                    if sheet[f'{key_col}{row}'].value not in (None, ''):
                        raise ValueError(f'{sheet.title}: edited data exceeds capacity {cap}; export a larger workbook')
                if count != len(snapshot['rows']):
                    raise ValueError(f'{sheet.title}: style refresh cannot invert added/deleted nested rows; use source input to regenerate. Native named chart references remain independent of this limitation.')
                for index, old in enumerate(snapshot['rows']):
                    for column, letter in binding['columns'].items():
                        if column in snapshot['formulas'] or column in snapshot.get('cell_formulas', {}).get(str(index), []):
                            continue
                        cell = sheet[f'{letter}{index + 2}']
                        value = cell.value
                        if cell.data_type == 'f':
                            value = cached[sheet.title][cell.coordinate].value
                            if value is None:
                                raise ValueError(f'{sheet.title}!{cell.coordinate}: formula has no cached result; recalculate and save in Excel/WPS')
                        old_value = old.get(column)
                        if isinstance(old_value, (dict, list)) and isinstance(value, str):
                            value = json.loads(value)
                        if value == old_value:
                            continue
                        paths = snapshot.get('source_paths')
                        pointer = paths[index].get(column) if paths and index < len(paths) else None
                        if not pointer:
                            raise ValueError(f'{sheet.title}!{cell.coordinate}: edited nested data has no source-path inverse mapping; regenerate from your edited source data instead of restoring old values')
                        _json_pointer_set(data, pointer, value)
            for token, cell in item.get('parameter_cells', {}).items():
                value = wb['参数'][cell].value
                if isinstance(style.get(token), (dict, list)) and isinstance(value, str):
                    value = json.loads(value)
                style[token] = value
            for index,view in enumerate(item['views']):
                if view.get('title_cell'):
                    address = view['title_cell'].split('!', 1)[1]
                    value=wb['参数'][address].value
                    if value != view.get('initial_title'):
                        style.setdefault('view_titles',{})[str(index)]=value
            result.append({'chart_id': item['chart_id'], 'data': data, 'style': style})
        return result
    finally:
        wb.close()
        cached.close()
