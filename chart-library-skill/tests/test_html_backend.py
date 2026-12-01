"""Behavior checks for standalone safe, interactive HTML from prepared facts."""
import importlib.util
import json
from pathlib import Path
import re
import sys
import tempfile
from types import ModuleType, SimpleNamespace
import unittest
from unittest.mock import patch

MODULE = Path(__file__).resolve().parents[1] / "chartlib/renderers/html_renderer.py"
spec = importlib.util.spec_from_file_location("tested_html_renderer", MODULE)
renderer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(renderer)


def table(rows=None):
    return SimpleNamespace(key="facts", columns=[
        SimpleNamespace(key="label", label="Category", unit=None),
        SimpleNamespace(key="value", label="Amount", unit="%"),
        SimpleNamespace(key="second", label="Other", unit=None),
        SimpleNamespace(key="x", label="Maturity", unit=None),
        SimpleNamespace(key="size", label="Prepared area", unit=None),
        SimpleNamespace(key="base", label="Cumulative start", unit=None)],
        rows=rows if rows is not None else [
            {"label": "同名", "value": 0, "second": 100, "x": 10, "size": 25, "base": 0},
            {"label": "同名", "value": 25, "second": 75, "x": 20, "size": 36, "base": 3}])


def chart(kind="table", rows=None, series=None, options=None):
    return SimpleNamespace(chart_id="c13_cohort_bars", data={},
        style={"title": "销售图", "font_family": ["Microsoft YaHei"]}, spec={}, warnings=[],
        tables=[table(rows)], views=[{"kind": kind, "title": "Test", "table": "facts",
        "category": "label", "series": series if series is not None else [
            {"name": "Revenue", "value": "value", "x": "x", "size": "size"}],
        "options": options or {}}])


def fake_plotly():
    package = ModuleType("plotly")
    package.__path__ = []
    offline = ModuleType("plotly.offline")
    offline.get_plotlyjs = lambda: "window.Plotly={newPlot:function(){return Promise.resolve()}};"
    return patch.dict(sys.modules, {"plotly": package, "plotly.offline": offline})


def payload(text):
    return json.loads(re.search(r'<script type="application/json" data-plot="[^"]+">(.*?)</script>', text, re.S).group(1))


class HtmlBackendTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.path = Path(self.directory.name) / "chart.html"

    def render(self, item, **kwargs):
        with fake_plotly():
            result = renderer.render_html(item, self.path, **kwargs)
        return result, self.path.read_text(encoding="utf-8")

    def test_information_layout_does_not_import_plotly(self):
        with patch.dict(sys.modules, {"plotly": None, "plotly.offline": None}):
            result = renderer.render_html(chart(), self.path)
        text = self.path.read_text(encoding="utf8")
        self.assertEqual(result["kind"], "html")
        self.assertIn('type="search"', text)
        self.assertIn("row.hidden=!yes", text)
        self.assertIn('role="status"', text)
        self.assertIn('title="25"', text)
        self.assertNotIn("Plotly.newPlot(", text.split("<script>")[0])

    def test_missing_optional_dependency_does_not_change_format(self):
        with patch.dict(sys.modules, {"plotly": None, "plotly.offline": None}):
            with self.assertRaisesRegex(ImportError, "pip install"):
                renderer.render_html(chart("bar"), self.path)
        self.assertFalse(self.path.exists())

    def test_all_chart_kinds_emit_actual_traces_and_original_facts(self):
        for kind in sorted(renderer._CHART_KINDS):
            with self.subTest(kind=kind):
                result, text = self.render(chart(kind))
                figure = payload(text)
                trace = figure["data"][0]
                field = "values" if kind == "donut" else "x" if kind in {"barh", "stacked_barh"} else "y"
                self.assertEqual(trace[field], [0, 25])
                self.assertIn("hovertemplate", trace)
                self.assertEqual(result["details"]["numeric_views"], 1)
                self.assertNotIn("<img", text)
                self.assertIsNone(re.search(r'<script[^>]+src=', text))

    def test_repeated_bar_labels_keep_separate_positions(self):
        _, text = self.render(chart("bar"))
        fig = payload(text)
        self.assertEqual(fig["data"][0]["x"], [0, 1])
        self.assertEqual(fig["layout"]["xaxis"]["ticktext"], ["同名", "同名"])

    def test_waterfall_bases_are_bound_to_prepared_column(self):
        _, text = self.render(chart("bar", series=[{"name": "contribution", "value": "value", "base": "base"}]))
        self.assertEqual(payload(text)["data"][0]["base"], [0, 3])

    def test_hidden_helper_series_are_not_visible_data(self):
        item = chart("stacked", series=[{"name": "offset", "value": "base"},
            {"name": "contribution", "value": "value", "base": "base"}],
            options={"waterfall": True, "hidden_series": ["base"]})
        item.tables[0].columns.append(SimpleNamespace(key="raw_value", label="Change", unit=None))
        for row in item.tables[0].rows:
            row["raw_value"] = row["value"]
        _, text = self.render(item)
        self.assertEqual(len(payload(text)["data"]), 1)
        self.assertEqual(payload(text)["data"][0]["name"], "contribution")

    def test_variable_width_geometry_consumes_prepared_widths(self):
        item = chart("stacked", options={"variable_width": True, "width": "size"})
        _, text = self.render(item)
        figure = payload(text)
        self.assertEqual(figure["data"][0]["width"], [25, 36])
        self.assertEqual(figure["data"][0]["x"], [12.5, 43])
        self.assertEqual(figure["layout"]["xaxis"]["type"], "linear")

    def test_bubble_does_not_recompute_prepared_area(self):
        _, text = self.render(chart("bubble"))
        marker = payload(text)["data"][0]["marker"]
        self.assertEqual(marker["size"], [25, 36])
        self.assertEqual(marker["sizemode"], "area")

    def test_no_static_image_or_cdn_in_either_mode(self):
        for offline in (True, False):
            _, text = self.render(chart("line"), offline=offline)
            self.assertIsNone(re.search(r'<(?:script|link|img)[^>]+(?:src|href)=["\']https?://', text))
            self.assertIn("window.Plotly=", text)

    def test_payload_and_markup_cannot_close_script(self):
        dangerous = '</script><script>alert("XSS")</script><img src=x onerror=alert(1)>'
        item = chart("bar", rows=[{"label": dangerous, "value": 3, "second": 1, "x": 1, "size": 1, "base": 0}])
        item.style["title"] = dangerous
        item.warnings = [dangerous]
        item.data["_source"] = dangerous
        _, text = self.render(item)
        self.assertNotIn(dangerous, text)
        self.assertNotIn('<img src=x', text)
        self.assertIn("\\u0026lt;", text)
        self.assertEqual(payload(text)["data"][0]["y"], [3])

    def test_long_and_nested_fields_are_expandable(self):
        item = chart(rows=[{"label": "长" * 150, "value": {"nested": "<script>"}}])
        _, text = self.render(item)
        self.assertIn('class="cell-detail"', text)
        self.assertIn("button.dataset.open", text)
        self.assertIn("&lt;script&gt;", text)

    def test_multiple_views_share_one_inline_library_and_include_facts(self):
        item = chart("bar")
        item.views.append({**item.views[0], "kind": "line"})
        result, text = self.render(item)
        self.assertEqual(text.count("window.Plotly="), 1)
        self.assertEqual(text.count('type="application/json"'), 2)
        self.assertEqual(result["details"]["views"], 2)
        self.assertIn('id="facts-2"', text)

    def test_invalid_input_is_explicit_and_existing_file_is_unchanged(self):
        self.path.write_text("previous complete file", encoding="utf8")
        cases = [chart("unknown"), chart("bar")]
        cases[1].views[0]["table"] = "missing"
        for item in cases:
            with fake_plotly(), self.assertRaises(ValueError):
                renderer.render_html(item, self.path)
            self.assertEqual(self.path.read_text(), "previous complete file")

    def test_nonfinite_values_are_rejected_not_serialized_as_null_or_infinity(self):
        item = chart("bar", rows=[{"label": "x", "value": float("inf"), "x": 0, "size": 1}])
        with fake_plotly(), self.assertRaisesRegex(ValueError, "finite"):
            renderer.render_html(item, self.path)

    def test_donut_and_bubble_negative_sizes_are_explicit_errors(self):
        for kind, key in (("donut", "value"), ("bubble", "size")):
            item = chart(kind)
            item.tables[0].rows[0][key] = -1
            with fake_plotly(), self.assertRaisesRegex(ValueError, "negative"):
                renderer.render_html(item, self.path)

    def test_line_missing_value_stays_missing_and_gaps_are_not_connected(self):
        item = chart("line")
        item.tables[0].rows[0]["value"] = None
        _, text = self.render(item)
        self.assertEqual(payload(text)["data"][0]["y"], [None, 25])
        self.assertFalse(payload(text)["data"][0]["connectgaps"])

    def test_real_plotly_accepts_every_numeric_view(self):
        try:
            import plotly.graph_objects as go
        except ImportError:
            self.skipTest("Install optional Plotly to validate its actual trace schema")
        for kind in sorted(renderer._CHART_KINDS):
            with self.subTest(kind=kind):
                item = chart(kind)
                figure = renderer._figure(item.views[0], item.tables[0], item.style)
                parsed = go.Figure(data=figure["data"], layout=figure["layout"])
                self.assertEqual(len(parsed.data), 1)
                self.assertEqual(list(parsed.data[0]["values" if kind == "donut" else "x" if kind in {"barh", "stacked_barh"} else "y"]), [0, 25])

    def test_real_offline_bundle_is_present_and_no_external_script_is_loaded(self):
        try:
            import plotly
        except ImportError:
            self.skipTest("Install optional Plotly to inspect the actual offline bundle")
        result = renderer.render_html(chart("bar"), self.path)
        text = self.path.read_text(encoding="utf8")
        self.assertTrue(result["details"]["offline"])
        self.assertGreater(len(text), 1_000_000)
        self.assertIn("plotly.js", text)
        self.assertIsNone(re.search(r'<script[^>]+src=', text))

    def test_heatmap_headers_and_cells_use_prepared_labels_and_values(self):
        item = chart("table", options={"heatmap": True, "column_labels": {"value": "France"}})
        _, text = self.render(item)
        self.assertIn('scope="col">France', text)
        self.assertIn('background:#DFD7CD', text)
        self.assertIn('background:#A8F0B8', text)

    def test_hover_uses_real_measure_not_grid_coordinates(self):
        item = chart("bubble", options={"hover_fields": ["label", "value"]})
        _, text = self.render(item)
        trace = payload(text)["data"][0]
        self.assertEqual(trace["customdata"], [["同名", 0], ["同名", 25]])
        self.assertIn("%{customdata[1]}", trace["hovertemplate"])

    def test_missing_gauge_stays_missing_and_has_visible_empty_state(self):
        item = chart("donut")
        for row in item.tables[0].rows:
            row["value"] = None
        _, text = self.render(item)
        fig = payload(text)
        self.assertEqual(fig["data"][0]["values"], [None, None])
        self.assertEqual(fig["layout"]["annotations"][0]["text"], "数据缺失 / No data")

    def test_all_forty_real_prepared_charts_render_without_data_drift(self):
        try:
            import plotly
        except ImportError:
            self.skipTest("Plotly is required for full forty-chart integration")
        own_root = MODULE.parents[2]
        core_root = own_root if (own_root / "chartlib/prepare.py").exists() else own_root.parent / "impl_core"
        legacy_root = own_root if (own_root / "themes").exists() else own_root.parent / "data-visualization-skill/chart-library-skill"
        if not (core_root / "chartlib/prepare.py").exists():
            self.skipTest("Core prepare implementation is not present in this isolated backend checkout")
        for root in (legacy_root, core_root):
            sys.path.insert(0, str(root))
            self.addCleanup(sys.path.remove, str(root))
        from chartlib.prepare import prepare
        from chartlib.registry import list_specs
        specs = list_specs()
        self.assertEqual({item["id"].split("_")[0] for item in specs}, {f"c{i:02d}" for i in range(1, 41)})
        for item in specs:
            short = item["id"].split("_")[0]
            candidates = [own_root / "examples" / (short + ".json"),
                          legacy_root / "examples" / (short + ".json"),
                          core_root / "examples" / (short + ".json")]
            example = next(path for path in candidates if path.exists())
            with self.subTest(chart=short):
                prepared = prepare(short, json.loads(example.read_text(encoding="utf8")))
                renderer.render_html(prepared, self.path)
                text = self.path.read_text(encoding="utf8")
                figures = [json.loads(value) for value in re.findall(r'<script type="application/json" data-plot="[^"]+">(.*?)</script>', text, re.S)]
                numeric = [view for view in prepared.views if view["kind"] != "table"]
                self.assertEqual(len(figures), len(numeric))
                by_key = {table.key: table for table in prepared.tables}
                for view, fig in zip(numeric, figures):
                    definitions = [definition for definition in view["series"]
                        if definition["value"] not in view["options"].get("hidden_series", [])
                        and definition.get("name") not in view["options"].get("hidden_series", [])]
                    self.assertEqual(len(fig["data"]), len(definitions))
                    for definition, trace in zip(definitions, fig["data"]):
                        expected = [row.get(definition["value"]) for row in by_key[view["table"]].rows]
                        field = "values" if view["kind"] == "donut" else "x" if view["kind"] in {"barh", "stacked_barh"} else "y"
                        self.assertEqual(trace[field], expected)
                self.assertNotIn("<img", text)
                self.assertIsNone(re.search(r'<script[^>]+src=', text))


if __name__ == "__main__":
    unittest.main()
