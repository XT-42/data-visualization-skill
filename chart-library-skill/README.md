# chart-library-skill · v2.0.0

40 consulting chart templates with editable Excel, Python, PNG, SVG and offline HTML. This is an incremental extension of the original library: existing module signatures and Figure-returning calls remain available. The original 37 sample datasets retain their source attribution; c38–c40 use explicitly synthetic examples.

[中文说明](README.zh-CN.md) · [40-chart catalog, screenshots, schemas and parameters](catalog.md) · [Migration](MIGRATION.md) · [Validation](validation/REPORT.md) · [Architecture](ARCHITECTURE.md)

## Install

Use Python 3.10 or newer and run from this directory:

```bash
python -m pip install -e .
python -m pip install -e ".[data,html,dev]"
```

Core dependencies: Matplotlib, NumPy, openpyxl, Pillow and jsonschema. Optional: pandas for DataFrames, Plotly for interactive charts, pytest for tests. Alternatively install the separate `requirements.txt`, `requirements-data.txt`, `requirements-html.txt` and `requirements-dev.txt` files. Excel uses **openpyxl only** because the workflow needs both creating workbooks and reading edited workbooks. Excel/WPS need not be installed to generate files.

## Export the same data

```python
from chartlib import render

data = {"items": [{"label": "Alpha", "value": 12}, {"label": "Beta", "value": 18}]}
render("c13", data, path="out/chart.xlsx")  # Excel is the default
render("c13", data, output="png", path="out/chart.png", style={"dpi": 200})
render("c13", data, output="svg", path="out/chart.svg")
render("c13", data, output="html", path="out/chart.html", offline=True)
```

Inputs: dict, JSON string/file, DataFrame, CSV or `.xlsx`. Tabular inputs require an explicit mapping so the library does not guess metrics or units:

```python
render("c13", "sales.xlsx", mapping={
    "sheet": "Sales", "items": {"label": "Team", "value": "Revenue"}
}, path="out/sales.xlsx")
```

Nested datasets use `mapping.tables` or `group_by`/`children`; see [INPUTS.md](INPUTS.md). Input files are never overwritten. Formula input cells require saved calculation results from Excel; the library cannot calculate arbitrary Excel formulas.

## Editable Excel and multiple charts

```python
from chartlib import ChartRequest, render_workbook, refresh_workbook

render_workbook([
    ChartRequest("c13", data, style={"title": "Revenue"}),
    ChartRequest("c05", data, style={"title": "Contribution"}),
], "out/dashboard.xlsx", capacity=1000)
refresh_workbook("out/dashboard-edited.xlsx", "out/dashboard-refreshed.xlsx")
```

Sheets: `数据` (data), `图表` (charts), `说明` (instructions), `参数` (parameters). Extra fact tables use `数据_02`, etc. Header comments include type hints/examples. Edit raw columns; derived columns contain formulas. Native series reference dynamic named ranges with a default capacity of 10,000 rows. Append contiguous rows and fill the raw key column; avoid blank separator rows. Derived columns are prefilled to capacity. The Excel Table records the initial range; **dynamic names drive chart expansion independently of that initial Table extent**.

Information layouts use editable linked worksheet cells. Their presentation row count does not expand automatically. Adding/removing structural rows, sections, nodes or series requires regeneration from updated JSON/CSV/Excel input. `refresh_workbook` supports mapped value/text edits and parameter edits, and explicitly rejects unsupported structural changes or unmapped edits. Titles update through linked parameter cells; other style changes need refresh. Keep the hidden `_chartlib_meta` sheet for round trips.

Grades are per chart: `native`, `approximated/chart`, `approximated/worksheet`. Complex maps, arrows and decorations use editable approximations; none of the current 40 Excel outputs requires a screenshot-only representation. `fallback="error"` refuses approximations before replacing an existing file. Consult the catalog for each alternative and its limits.

## Command line

```bash
python -m chartlib render --chart c13 --data sales.xlsx --mapping mapping.json --out out/chart.xlsx
python -m chartlib render --chart c05 --data examples/c05.json --out out/chart.svg
python -m chartlib render --chart c06 --data examples/c06.json --out out/chart.html --offline
python -m chartlib refresh --data out/edited.xlsx --out out/refreshed.xlsx
```

The installed `chartlib` command is equivalent. Subcommand `--help` lists the options.

## Existing calls and themes

```python
from charts import render_chart
from charts._common import save
fig = render_chart("c05", {"items": [{"label": "A", "value": 5}]},
                   title="Contribution", theme="bcg_green")
save(fig, "out/legacy", formats=("png", "svg"))
```

Module `render(...)`, aliases and Figure returns are retained. New `chartlib.render(...)` is a separate file API returning `RenderResult`. Numerical/layout corrections and the minimum Python version are explained in [MIGRATION.md](MIGRATION.md).

Themes: `bcg_green`, `bcg_dark`, `bcg_retail`, `bcg_cgf`, `bcg_payments`, `bcg_consumer`, `mckinsey`. For Chinese set `style={"font_family": ["Microsoft YaHei", "Noto Sans CJK SC", "DejaVu Sans"]}` and install a matching font. PNG supports `dpi`; SVG retains editable `<text>` nodes, requiring the destination font. `figsize` uses inches and controls PNG/SVG; Excel and HTML use their own layouts. Static exports over 40 megapixels are explicitly rejected with alternatives.

HTML embeds scripts and data in one file, with no CDN dependency. Numeric charts offer Plotly hover, zoom and legend controls; information layouts offer searchable/expandable tables. Custom geometry is simplified with warnings. In v2, `offline=False` also emits a self-contained file. Plotly HTML is several MB per file.

## Verify and extend

```bash
python -m pytest tests/test_core.py tests/test_excel_backend.py tests/test_html_backend.py tests/test_legacy_regressions.py tests/test_public_api.py tests/test_review_regressions.py -q
python tests/test_all.py
python scripts/validate_formats.py --out tests/artifacts/formats
python scripts/validate_boundaries.py --out tests/artifacts/boundaries
python scripts/build_catalog.py
```

All 40 charts have original-example checks in four formats. Boundary cases include random data, one row, nulls, 128 rows/panels, extremes and long Chinese labels; empty and nonfinite inputs are expected errors. [Validation](validation/REPORT.md) records actual results and unverified WPS/browser behavior. File generation does not establish pixel-level equivalence.

## FAQ

- **Editable Excel?** Native and approximated chart objects retain editable series; infographic layouts use linked cells. Check the chart grade.
- **Additional rows?** Contiguous native chart data expands within capacity; infographic presentation layouts and structural changes need regeneration.
- **Missing numbers?** Nullable metrics remain missing. Composition operators explicitly treat missing/nonpositive contributions as zero weight. Units are never inferred or converted.
- **WPS compatibility?** Standard OOXML, no macros or external data links. WPS rendering/dynamic names require acceptance checks on the installed version; no WPS certification is claimed.
- **Add a chart or format?** Add its spec/semantic adapter and Matplotlib module, reusing the renderers. Add a renderer for a new output family. See the architecture guide.

Code license: [LICENSE](LICENSE). Original example data and publication names retain source attribution. The library is not affiliated with the report publishers.
