"""Behavior checks for defects exposed by the v2 audit."""
import inspect
import io
import json
import pathlib
import sys
import unittest
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from charts import render_chart


class LegacyRegressions(unittest.TestCase):
    def tearDown(self):
        plt.close('all')

    def test_waterfall_negative_accumulation_stays_in_domain(self):
        fig = render_chart('c05', {'items': [{'label': 'A', 'value': -5},
                                           {'label': 'B', 'value': -5}]})
        lo, hi = fig.axes[0].get_ylim()
        for patch in fig.axes[0].patches:
            bottom, top = patch.get_y(), patch.get_y() + patch.get_height()
            self.assertLessEqual(lo, min(bottom, top))
            self.assertGreaterEqual(hi, max(bottom, top))

    def test_stacked_growth_uses_percentage_coordinate_domain(self):
        data = json.loads((ROOT / 'examples/c24.json').read_text(encoding='utf8'))
        fig = render_chart('c24', data)
        self.assertGreaterEqual(fig.axes[0].get_ylim()[1], 125)
        for patch in fig.axes[0].patches:
            if hasattr(patch, 'get_height'):
                self.assertLessEqual(patch.get_y() + patch.get_height(), 130)
        buf = io.BytesIO()
        fig.savefig(buf, format='png', dpi=60, bbox_inches='tight')
        import struct
        w, h = struct.unpack('>II', buf.getvalue()[16:24])
        self.assertLess(w * h, 2_000_000)

    def test_svg_keeps_text_nodes(self):
        fig = render_chart('c13', {'items': [{'label': 'Editable', 'value': 9}]})
        buf = io.StringIO()
        fig.savefig(buf, format='svg')
        nodes = ET.fromstring(buf.getvalue()).iter()
        self.assertTrue(any(n.tag.endswith('}text') for n in nodes))

    def test_benchmark_is_in_domain(self):
        fig = render_chart('c13', {'items': [{'label': 'A', 'value': 9}],
                                 'benchmark': 200})
        self.assertGreater(fig.axes[0].get_ylim()[1], 200)

    def test_missing_donut_value_is_not_labeled_zero(self):
        fig = render_chart('c14', {'gauges': [{'value': None, 'label': 'Missing'}]})
        labels = [t.get_text() for t in fig.axes[0].texts]
        self.assertIn('–', labels)
        self.assertNotIn('0%', labels)

    def test_registered_themes_can_supply_special_tokens(self):
        for cid in ['c18', 'c28', 'c29', 'c31', 'c32', 'c36']:
            data = json.loads((ROOT / f'examples/{cid}.json').read_text(encoding='utf8'))
            fig = render_chart(cid, data, theme='bcg_green')
            fig.canvas.draw()
            plt.close(fig)

    def test_normalized_value_labels_match_geometry(self):
        data = {'groups': [{'name': 'One', 'segments': [
            {'label': 'A', 'value': 2}, {'label': 'B', 'value': 2}]}]}
        fig = render_chart('c34', data)
        self.assertGreaterEqual(sum(t.get_text() == '50%' for t in fig.axes[0].texts), 2)


if __name__ == '__main__':
    unittest.main()
