"""Behavior tests for editable, bounded Excel output; no client rendering claims."""
import copy
import json
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

from openpyxl import load_workbook
from chartlib.models import Column, DataTable, PreparedChart
from chartlib.renderers.excel_renderer import render_workbook, read_requests


class ExcelBackendTests(unittest.TestCase):
    def test_chart_fill_choice_is_valid_ooxml(self):
        p = self.chart('stacked')
        p.views[0]['options'] = {'hidden_series': ['value']}
        render_workbook([p], self.path, capacity=20)
        with ZipFile(self.path) as z:
            for name in z.namelist():
                if name.startswith('xl/charts/chart') and name.endswith('.xml'):
                    root = ET.fromstring(z.read(name))
                    for node in root.iter():
                        fills = [c for c in node if c.tag.rsplit('}',1)[-1] in ('solidFill','noFill','gradFill','pattFill','blipFill','grpFill')]
                        self.assertLessEqual(len(fills), 1, 'Conflicting fill choices make Excel reject the workbook')

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / 'chart.xlsx'

    def tearDown(self):
        self.temp.cleanup()

    def chart(self, kind='bar', chart_id='c13_cohort_bars', formulas=None):
        cols = [Column('label', '中文类别'), Column('value', '销售额', 'number'),
                Column('x', 'X', 'number'), Column('size', '面积', 'number')]
        rows = [{'label': '商品甲', 'value': 10, 'x': 1, 'size': 50},
                {'label': '商品乙', 'value': None, 'x': 2, 'size': 120}]
        table = DataTable('items', cols, rows, formulas or {})
        view = {'kind': kind, 'table': 'items', 'category': 'label', 'title': '示例',
                'series': [{'name': '销售额', 'value': 'value', 'x': 'x', 'size': 'size'}]}
        return PreparedChart(chart_id, {'items': copy.deepcopy(rows)},
                             {'title': '中文标题', 'font_family': ['Microsoft YaHei'], 'green_dark': '#006633'},
                             {}, [table], [view])

    def test_native_bar_dynamic_refs_title_null_and_metadata(self):
        p = self.chart()
        result = render_workbook([p], self.path, capacity=20)
        self.assertEqual(result[0]['level'], 'native')
        wb = load_workbook(self.path)
        self.assertEqual(wb.sheetnames[:2], ['数据', '图表'])
        chart = wb['图表']._charts[0]
        self.assertEqual(chart.series[0].val.numRef.f, "'数据'!CL_1_2")
        self.assertEqual(chart.series[0].cat.strRef.f, "'数据'!CL_1_1")
        self.assertIn('COUNTA', wb.defined_names['CL_1_2'].attr_text)
        self.assertIn('$A$21', wb.defined_names['CL_1_2'].attr_text)
        self.assertIsNone(wb['数据']['B3'].value)
        self.assertEqual(chart.display_blanks, 'gap')
        self.assertTrue(chart.title.tx.strRef.f.startswith("'参数'!$B$"))
        self.assertEqual(wb['_chartlib_meta'].sheet_state, 'veryHidden')
        self.assertIn('类型', wb['数据']['B1'].comment.text)
        self.assertTrue(any('WPS' in warning and 'OOXML' in warning for warning in result[0]['warnings']))
        wb.close()

    def test_waterfall_helper_series_is_native_and_hidden(self):
        p = self.chart('stacked', 'c05_waterfall_cagr')
        p.tables[0].columns += [Column('offset', '起点', 'number'), Column('raw', '原值', 'number')]
        p.tables[0].rows[0].update(offset=0, raw=10)
        p.tables[0].rows[1].update(offset=10, raw=-3)
        p.tables[0].formulas = {'offset': {'op': 'cumsum', 'column': 'raw', 'exclude_current': True}}
        p.views[0]['series'].insert(0, {'name': '起点', 'value': 'offset'})
        p.views[0]['options'] = {'waterfall': True, 'hidden_series': ['offset']}
        result = render_workbook([p], self.path, capacity=20)
        wb = load_workbook(self.path)
        chart = wb['图表']._charts[0]
        self.assertEqual(chart.grouping, 'stacked')
        self.assertTrue(chart.series[0].graphicalProperties.noFill)
        self.assertEqual(chart.series[0].val.numRef.f, "'数据'!CL_1_5")
        self.assertIn('IF($A21="","",', wb['数据']['E21'].value)
        self.assertIn('SUM(', wb['数据']['E3'].value)
        self.assertEqual(result[0]['level'], 'approximated')
        wb.close()

    def test_bubble_uses_prepared_area_and_shared_formula(self):
        p = self.chart('bubble', 'c06_bubble_matrix', {'size': {'op': 'log_area', 'column': 'value'}})
        render_workbook([p], self.path, capacity=20)
        wb = load_workbook(self.path)
        chart = wb['图表']._charts[0]
        self.assertEqual(chart.series[0].bubbleSize.numRef.f, "'数据'!CL_1_4")
        self.assertEqual(chart.series[0].xVal.numRef.f, "'数据'!CL_1_3")
        self.assertEqual(chart.sizeRepresents, 'area')
        self.assertIn('357*LOG10(', wb['数据']['D2'].value)
        wb.close()

    def test_every_contract_view_kind_roundtrips_without_images(self):
        kinds = ['bar', 'barh', 'stacked', 'stacked_barh', 'line', 'area', 'bubble', 'scatter', 'donut', 'table']
        result = render_workbook([self.chart(kind) for kind in kinds], self.path, capacity=20)
        wb = load_workbook(self.path)
        self.assertEqual(len(wb['图表']._charts), 9)
        self.assertEqual(len(wb['图表']._images), 0)
        self.assertEqual(result[-1]['level'], 'approximated')
        self.assertEqual(result[-1]['kind'], 'worksheet')
        self.assertEqual(len({entry['details']['tables']['items']['sheet'] for entry in result}), 10)
        with ZipFile(self.path) as z:
            self.assertEqual(len([n for n in z.namelist() if n.startswith('xl/charts/chart') and n.endswith('.xml')]), 9)
        wb.close()

    def test_text_labels_cannot_inject_formulas(self):
        p = self.chart()
        p.tables[0].rows[0]['label'] = '=HYPERLINK("https://example.com","click")'
        p.style['title'] = '=1+1'
        render_workbook([p], self.path, capacity=20)
        wb = load_workbook(self.path)
        self.assertEqual(wb['数据']['A2'].data_type, 's')
        title = wb['图表']._charts[0].title.tx.strRef.f
        cell = title.split('!', 1)[1].replace('$', '')
        self.assertEqual(wb['参数'][cell].data_type, 's')
        wb.close()

    def test_capacity_unknown_kind_and_missing_raw_key_fail_before_output(self):
        for cap in (0, True, 1, 1048576):
            with self.subTest(cap=cap), self.assertRaises(ValueError):
                render_workbook([self.chart()], self.path, capacity=cap)
        p = self.chart('unknown')
        with self.assertRaisesRegex(ValueError, 'unsupported'):
            render_workbook([p], self.path, capacity=20)
        p = self.chart()
        p.tables[0].formulas = {c.key: {'op': 'identity', 'column': c.key} for c in p.tables[0].columns}
        with self.assertRaisesRegex(ValueError, 'raw key'):
            render_workbook([p], self.path, capacity=20)
        self.assertFalse(self.path.exists())

    def test_value_edits_and_append_do_not_change_dynamic_reference_formula(self):
        render_workbook([self.chart()], self.path, capacity=20)
        wb = load_workbook(self.path)
        formula = wb.defined_names['CL_1_2'].attr_text
        wb['数据']['B2'] = 42
        wb['数据'].append(['新增', 5, 3, 50])
        wb.save(self.path)
        wb.close()
        again = load_workbook(self.path)
        self.assertEqual(again.defined_names['CL_1_2'].attr_text, formula)
        self.assertEqual(again['数据']['B2'].value, 42)
        self.assertEqual(again['图表']._charts[0].series[0].val.numRef.f, "'数据'!CL_1_2")
        again.close()
        # Structural reference survival is not proof of client chart recalculation.

    def test_refresh_parameter_and_mapped_value_edits_preserve_changes(self):
        p = self.chart()
        p.tables[0].source_paths = [{key: f'/items/{i}/{key}' for key in row}
                                  for i, row in enumerate(p.tables[0].rows)]
        render_workbook([p], self.path, capacity=20)
        wb = load_workbook(self.path)
        wb['数据']['B2'] = 123
        title = wb['图表']._charts[0].title.tx.strRef.f.split('!', 1)[1].replace('$', '')
        wb['参数'][title] = '修改标题'
        wb.save(self.path)
        wb.close()
        request = read_requests(self.path)[0]
        self.assertEqual(request['data']['items'][0]['value'], 123)
        self.assertEqual(request['style']['font_family'], ['Microsoft YaHei'])
        from chartlib import refresh_workbook
        target=Path(self.temp.name)/'refreshed.xlsx'
        refresh_workbook(self.path,target,capacity=20)
        refreshed=load_workbook(target)
        ref=refreshed['图表']._charts[0].title.tx.strRef.f.split('!',1)[1].replace('$','')
        self.assertEqual(refreshed['参数'][ref].value,'修改标题')
        self.assertEqual(refreshed['数据']['B2'].value,123)
        refreshed.close()

    def test_refresh_refuses_unsupported_inverse_or_missing_formula_cache(self):
        render_workbook([self.chart()], self.path, capacity=20)
        wb = load_workbook(self.path)
        wb['数据']['B2'] = 123
        wb.save(self.path)
        wb.close()
        with self.assertRaisesRegex(ValueError, 'no source-path inverse mapping'):
            read_requests(self.path)
        wb = load_workbook(self.path)
        wb['数据']['B2'] = '=1+2'
        wb.save(self.path)
        wb.close()
        with self.assertRaisesRegex(ValueError, 'no cached result'):
            read_requests(self.path)


if __name__ == '__main__':
    unittest.main()
