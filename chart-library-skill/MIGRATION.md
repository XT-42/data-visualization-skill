# Migrating to 2.0.0 / v2 迁移说明

The v2 package targets Python 3.10+. Existing chart module names, short aliases,
`render_chart(chart_id, data, **kwargs)`, individual `render` signatures, and
their Matplotlib Figure return values remain available. The new `chartlib.render`
file API returns a RenderResult and defaults to Excel; it is an additional API.

## Expected corrected output / 修复后的预期视觉变化

- C24 uses a 0–130 percentage coordinate domain rather than 0–1.3. Its previous
  very tall PNG was a bug and is not a compatibility golden image.
- C05 axis bounds include cumulative negative contributions and negative totals.
- C13 includes its benchmark line when calculating the y domain.
- C39 imports Rectangle and uses display-sized bubble markers.
- C40 labels use axes-fraction coordinates correctly and its dots keep a fixed
  display size instead of distorted data-coordinate circles.
- C34/C38 normalized percentage labels now match normalized geometric shares.
- C14/C32 missing values display a dash rather than a misleading zero.
- SVG text is retained as text; recipients need the chosen font installed.
- Registered themes provide fallback tokens for previously failing combinations.

These are deliberate fixes; no public chart function signature is removed.

## Input and installation / 输入与安装

The new API validates nested chart schemas, non-finite values, dimensions,
references and explicit spreadsheet mappings. It reports field paths rather
than relying on late Python exceptions. Legacy APIs preserve their direct calls;
the new validation contract does not silently reinterpret formatted strings such
as `5–10%` or `$191T` as single numeric measures.

Core requirements now include openpyxl. Pandas is an optional `data` dependency;
install `requirements-data.txt` or `.[data]` for DataFrame workflows. Plotly is
optional for HTML statistics; install `requirements-html.txt` or `.[html]`.
No output silently downloads or installs dependencies.

## Workbook editing / 工作簿编辑

Native charts reference worksheet cells. Derived values use formulas where
implemented. Editable worksheet layouts are labeled `approximated / worksheet`,
never native Chart objects. Dynamic names have an explicit capacity and require
continuous nonblank keys. Excel/WPS client verification is reported separately
from structural openpyxl checks.

Titles can reference parameter cells. Fonts and colors need regeneration:
`python -m chartlib refresh --data old.xlsx --out refreshed.xlsx`.
The source file is never overwritten by this command. Static image fallback,
if used, needs regeneration after data edits and is always disclosed.

openpyxl does not evaluate formulas. Formula input cells without a saved numeric
cache require recalculation and saving in a spreadsheet application first.

C29 interprets the left side as a magnitude: positive or negative raw inputs
produce a left-facing value of `-abs(raw)` in shared facts and Excel formulas.
C26 preserves growth records even when optional CAGR values are omitted.
Workbook refresh preserves individual view titles and applies only edited titles.
