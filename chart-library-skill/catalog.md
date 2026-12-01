# 图表目录 · v2.0.0

本目录由 `python scripts/build_catalog.py` 从 spec 与验证记录生成。40 张图保留独立 Python 入口；统一文件入口默认输出 Excel。

`native` 表示原生图表；`approximated/chart` 表示原生图表加辅助列或简化布局；`approximated/worksheet` 表示可编辑单元格信息图。当前无必须以图片交付的 Excel 图。HTML 的信息图采用可搜索表格；其余使用内嵌 Plotly。

支持等级表示实现方式，不表示与原图像素相同。Excel 客户端、WPS、浏览器及边界验证范围见 [验证报告](validation/REPORT.md)。所有字段的原始说明及单位见各节的旧接口说明。

| 图表 | Excel 等级 / 实现 | PNG | SVG | HTML |
|---|---|---|---|---|
| [c01_regional_growth_combo](#c01_regional_growth_combo) | approximated/chart | native | native · 可编辑文字 | approximated |
| [c02_ranked_dual_bar](#c02_ranked_dual_bar) | native/chart | native | native · 可编辑文字 | approximated |
| [c03_stacked_pair](#c03_stacked_pair) | native/chart | native | native · 可编辑文字 | approximated |
| [c04_dark_range_table](#c04_dark_range_table) | approximated/chart | native | native · 可编辑文字 | native |
| [c05_waterfall_cagr](#c05_waterfall_cagr) | approximated/chart | native | native · 可编辑文字 | approximated |
| [c06_bubble_matrix](#c06_bubble_matrix) | native/chart | native | native · 可编辑文字 | approximated |
| [c07_roadmap_matrix](#c07_roadmap_matrix) | approximated/worksheet | native | native · 可编辑文字 | approximated |
| [c08_dot_matrix](#c08_dot_matrix) | approximated/chart | native | native · 可编辑文字 | approximated |
| [c09_kpi_cards](#c09_kpi_cards) | approximated/worksheet | native | native · 可编辑文字 | approximated |
| [c10_value_chain_heatmap](#c10_value_chain_heatmap) | approximated/worksheet | native | native · 可编辑文字 | approximated |
| [c11_kpi_icon_stats](#c11_kpi_icon_stats) | approximated/worksheet | native | native · 可编辑文字 | approximated |
| [c12_before_after_bars](#c12_before_after_bars) | native/chart | native | native · 可编辑文字 | native |
| [c13_cohort_bars](#c13_cohort_bars) | native/chart | native | native · 可编辑文字 | native |
| [c14_donut_gauges](#c14_donut_gauges) | native/chart | native | native · 可编辑文字 | native |
| [c15_highlight_ranked_bars](#c15_highlight_ranked_bars) | native/chart | native | native · 可编辑文字 | native |
| [c16_diverging_dual_panel](#c16_diverging_dual_panel) | approximated/chart | native | native · 可编辑文字 | native |
| [c17_adoption_matrix](#c17_adoption_matrix) | approximated/worksheet | native | native · 可编辑文字 | approximated |
| [c18_maturity_stacked_bars](#c18_maturity_stacked_bars) | native/chart | native | native · 可编辑文字 | native |
| [c19_grouped_range_bars](#c19_grouped_range_bars) | approximated/chart | native | native · 可编辑文字 | native |
| [c20_today_future_flow](#c20_today_future_flow) | approximated/worksheet | native | native · 可编辑文字 | approximated |
| [c21_tech_stack_layers](#c21_tech_stack_layers) | approximated/worksheet | native | native · 可编辑文字 | approximated |
| [c22_booking_center_wide_table](#c22_booking_center_wide_table) | approximated/worksheet | native | native · 可编辑文字 | approximated |
| [c23_flow_map](#c23_flow_map) | approximated/chart | native | native · 可编辑文字 | approximated |
| [c24_growth_decomposition](#c24_growth_decomposition) | approximated/chart | native | native · 可编辑文字 | approximated |
| [c25_driver_tree](#c25_driver_tree) | approximated/chart | native | native · 可编辑文字 | approximated |
| [c26_forecast_stacked_cagr](#c26_forecast_stacked_cagr) | approximated/chart | native | native · 可编辑文字 | approximated |
| [c27_tsr_index_lines](#c27_tsr_index_lines) | approximated/chart | native | native · 可编辑文字 | approximated |
| [c28_battleground_matrix](#c28_battleground_matrix) | approximated/worksheet | native | native · 可编辑文字 | approximated |
| [c29_diverging_sentiment_bars](#c29_diverging_sentiment_bars) | approximated/chart | native | native · 可编辑文字 | approximated |
| [c30_grouped_period_bars](#c30_grouped_period_bars) | approximated/chart | native | native · 可编辑文字 | approximated |
| [c31_category_heatmap](#c31_category_heatmap) | approximated/worksheet | native | native · 可编辑文字 | approximated |
| [c32_donut_matrix](#c32_donut_matrix) | approximated/chart | native | native · 可编辑文字 | native |
| [c33_value_multiples](#c33_value_multiples) | approximated/chart | native | native · 可编辑文字 | native |
| [c34_value_decomposition](#c34_value_decomposition) | approximated/chart | native | native · 可编辑文字 | approximated |
| [c35_workflow_impact_table](#c35_workflow_impact_table) | approximated/chart | native | native · 可编辑文字 | approximated |
| [c36_stage_distribution](#c36_stage_distribution) | approximated/chart | native | native · 可编辑文字 | approximated |
| [c37_iceberg_challenges](#c37_iceberg_challenges) | approximated/chart | native | native · 可编辑文字 | approximated |
| [c38_marimekko](#c38_marimekko) | approximated/chart | native | native · 可编辑文字 | approximated |
| [c39_small_multiples](#c39_small_multiples) | native/chart | native | native · 可编辑文字 | approximated |
| [c40_dot_distribution](#c40_dot_distribution) | native/chart | native | native · 可编辑文字 | native |

## c01_regional_growth_combo

C01 — Regional growth combo (Exhibit 1, p5).

![c01_regional_growth_combo 示例](examples/output/c01_regional_growth_combo.png)

数据：[完整示例](examples/c01.json) · [JSON spec](chartlib/specs/c01_regional_growth_combo.json) · [独立实现](charts/c01_regional_growth_combo.py)

Excel：**approximated/chart**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c01", "examples/c01.json", path="out/c01.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG Global Wealth Report 2026, Exhibit 1 (p5). Values transcribed from the public report." |
| $.regions | array | 是 | 见样例 JSON |
| $.regions[] | object | 是 | 见样例 JSON |
| $.regions[].name | string | 否 | "Global" |
| $.regions[].usd | number / null | 否 | 10.7 |
| $.regions[].local | number / null | 否 | 7.4 |
| $.regions[].cagr_usd | number / null | 否 | 7 |
| $.regions[].cagr_local | number / null | 否 | 7 |
| $.table_years | array | 否 | 见样例 JSON |
| $.table_years[] | string | 是 | "2024" |
| $.tables | array | 否 | 见样例 JSON |
| $.tables[] | object | 是 | 见样例 JSON |
| $.tables[].region | string | 否 | "Global" |
| $.tables[].rows | array | 否 | 见样例 JSON |
| $.tables[].rows[] | object | 是 | 见样例 JSON |
| $.tables[].rows[].asset | string | 否 | "Financial assets" |
| $.tables[].rows[].y2024 | number / null | 否 | 300.5 |
| $.tables[].rows[].y2025 | number / null | 否 | 332.7 |
| $.tables[].rows[].y2030 | number / null | 否 | 457.1 |
| $.tables[].rows[].growth | number / null | 否 | 10.7 |
| $.tables[].rows[].cagr | number / null | 否 | 7 |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `show_tables` | `true` | 是否显示原静态图的附表；多格式语义表保留数据 |
| `bar_width` | `0.32` | 旧 Matplotlib 布局中的柱宽 |
| `value_decimals` | `1` | 旧静态图数值小数位数 |
| `table_columns` | `2` | 旧静态图附表布局列数 |
| `source` | `null` | 来源注释 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C01 — Regional growth combo (Exhibit 1, p5).

Grouped vertical bars (US$ vs local-currency growth) + CAGR dot pairs
+ optional grid of per-region data tables.

ASSUMPTION: the original light-gray world-map silhouette background is
replaced by a plain light band (original map vector not extractable).

Data schema (dict / JSON):
{
  "regions": [
    {"name": "Global", "usd": 10.7, "local": 7.4,
     "cagr_usd": 7, "cagr_local": 7}, ...
  ],
  "tables": [                       # optional, used when show_tables=True
    {"region": "Global",
     "rows": [
       {"asset": "Financial assets", "y2024": 300.5, "y2025": 332.7,
        "y2030": 457.1, "growth": 10.7, "cagr": 7}, ...
     ]}, ...
  ],
  "table_years": ["2024", "2025", "2030"]   # optional column headers
}
All numeric fields tolerate None/NaN (skipped gracefully).
```

</details>

已知差异：

- CAGR dot pairs are represented by a separate editable view
- original map silhouette was already simplified.
- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Information-layout view uses editable linked worksheet cells
- it is not an Excel chart object. Appended rows require regenerating this presentation layout
- source table remains editable.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c02_ranked_dual_bar

C02 — Ranked dual-year bar chart (Exhibit 2, p6).

![c02_ranked_dual_bar 示例](examples/output/c02_ranked_dual_bar.png)

数据：[完整示例](examples/c02.json) · [JSON spec](chartlib/specs/c02_ranked_dual_bar.json) · [独立实现](charts/c02_ranked_dual_bar.py)

Excel：**native/chart**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c02", "examples/c02.json", path="out/c02.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG Global Wealth Report 2026, Exhibit 2 (p6). Values transcribed from the public report." |
| $.now_label | string | 否 | "2025" |
| $.future_label | string | 否 | "2030" |
| $.size_header | string | 否 | "SIZE ($TRILLIONS)" |
| $.cagr_header | string | 否 | "CAGR 2025-2030" |
| $.growth_header | string | 否 | "GROWTH 2024-2025" |
| $.rows | array | 是 | 见样例 JSON |
| $.rows[] | object | 是 | 见样例 JSON |
| $.rows[].rank | number / string / null | 否 | 1 |
| $.rows[].name | string | 否 | "Hong Kong" |
| $.rows[].v_now | number / null | 否 | 2.9 |
| $.rows[].v_future | number / null | 否 | 4.6 |
| $.rows[].cagr | number / null | 否 | 9 |
| $.rows[].growth_text | string | 否 | "$284B \| 10.7%" |
| $.rows[].group | string | 否 | "growth" |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `row_height` | `0.42` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |
| `source` | `null` | 来源注释 |
| `show_legend` | `true` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C02 — Ranked dual-year bar chart (Exhibit 2, p6).

Horizontal ranked bars: light full bar = future size, dark overlay = current
size; rank badges left; CAGR and growth text columns right.

Data schema:
{
  "rows": [
    {"rank": 1, "name": "Hong Kong", "v_now": 2.9, "v_future": 4.6,
     "cagr": 9, "growth_text": "$284B | 10.7%", "group": "growth"}, ...
  ],
  "now_label": "2025", "future_label": "2030",
  "size_header": "SIZE ($TRILLIONS)", "cagr_header": "CAGR",
  "growth_header": "GROWTH"
}
group: "growth" -> bright green overlay, "mature" (default) -> dark green.
Missing v_future falls back to v_now; NaN values are skipped.
```

</details>

已知差异：

- Rank/CAGR/growth annotation columns are preserved in the editable source table.
- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.

## c03_stacked_pair

C03 — Paired 100% stacked columns with cross-year connectors (Exhibit 3, p7).

![c03_stacked_pair 示例](examples/output/c03_stacked_pair.png)

数据：[完整示例](examples/c03.json) · [JSON spec](chartlib/specs/c03_stacked_pair.json) · [独立实现](charts/c03_stacked_pair.py)

Excel：**native/chart**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c03", "examples/c03.json", path="out/c03.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG Global Wealth Report 2026, Exhibit 3 (p7). Values transcribed from the public report; may not sum to 100  |
| $.unit_header | string | 否 | "CROSS-BORDER WEALTH BY SOURCE MARKET (IN $TRILLIONS)" |
| $.panels | array | 是 | 见样例 JSON |
| $.panels[] | object | 是 | 见样例 JSON |
| $.panels[].title | string | 否 | "Hong Kong" |
| $.panels[].years | array | 否 | 见样例 JSON |
| $.panels[].years[] | string | 是 | "2025" |
| $.panels[].totals | array | 否 | 见样例 JSON |
| $.panels[].totals[] | number / null | 是 | 2.9 |
| $.panels[].highlight | string / integer / null | 否 | "max" |
| $.panels[].segments | array | 是 | 见样例 JSON |
| $.panels[].segments[] | object | 是 | 见样例 JSON |
| $.panels[].segments[].label | string | 是 | "Mainland China" |
| $.panels[].segments[].values | array | 是 | 见样例 JSON |
| $.panels[].segments[].values[] | number / null | 是 | 59 |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `col_width` | `0.55` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |
| `source` | `null` | 来源注释 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C03 — Paired 100% stacked columns with cross-year connectors (Exhibit 3, p7).

Each panel: two stacked columns (e.g. 2025 / 2030), same-source segments
linked by dashed lines; largest segment highlighted bright green, others
use the BCG gray ramp (dark at top).

Data schema:
{
  "panels": [
    {"title": "Hong Kong",
     "years": ["2025", "2030"],
     "totals": [2.9, 4.6],                 # optional, printed above columns
     "segments": [                          # bottom -> top order
        {"label": "Mainland China", "values": [59, 68]}, ...
     ],
     "highlight": "max"                     # or integer index, or null
    }, ...
  ],
  "unit_header": "CROSS-BORDER WEALTH BY SOURCE MARKET (IN $TRILLIONS)"
}
Values are normalized to 100% per column; None/NaN treated as 0.
```

</details>

已知差异：

- Cross-year dashed connectors and free-positioned legends are approximated.
- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.

## c04_dark_range_table

C04 — Dark range-bar table (unnumbered sidebar exhibit, p8).

![c04_dark_range_table 示例](examples/output/c04_dark_range_table.png)

数据：[完整示例](examples/c04.json) · [JSON spec](chartlib/specs/c04_dark_range_table.json) · [独立实现](charts/c04_dark_range_table.py)

Excel：**approximated/chart**。HTML：**native**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c04", "examples/c04.json", path="out/c04.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "Market names and numeric ranges: BCG Global Wealth Report 2026 sidebar exhibit (p8). Definition texts are GEN |
| $.headers | object | 否 | 见样例 JSON |
| $.headers.market | string | 否 | "MARKET" |
| $.headers.aum | string | 否 | "AUM ($BILLIONS, RANGE)" |
| $.headers.cagr | string | 否 | "ESTIMATED CAGR (2022-2025)" |
| $.headers.firms | string | 否 | "FIRMS" |
| $.headers.definition | string | 否 | "DEFINITION" |
| $.rows | array | 是 | 见样例 JSON |
| $.rows[] | object | 是 | 见样例 JSON |
| $.rows[].market | string | 否 | "US" |
| $.rows[].aum_min | number / null | 否 | 3500 |
| $.rows[].aum_max | number / null | 否 | 4000 |
| $.rows[].aum_text | string | 否 | "3.5K-4K" |
| $.rows[].cagr | string | 否 | "10%" |
| $.rows[].firms | string | 否 | "8K-10K" |
| $.rows[].definition | string | 否 | "Registered independent investment advisors" |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `row_height` | `0.52` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |
| `source` | `null` | 来源注释 |
| `definition_width` | `34` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C04 — Dark range-bar table (unnumbered sidebar exhibit, p8).

Dark-background hybrid table: each row shows a market, an AUM range bar
(min..max), plus CAGR / firms / definition text columns.

Data schema:
{
  "rows": [
    {"market": "US", "aum_min": 3500, "aum_max": 4000,
     "cagr": "10%", "firms": "8K-10K", "definition": "..."}, ...
  ],
  "headers": {"market": "MARKET", "aum": "AUM ($BILLIONS, RANGE)",
              "cagr": "ESTIMATED CAGR", "firms": "FIRMS",
              "definition": "DEFINITION"}
}
aum values numeric; cagr/firms/definition are display strings.
Rows with missing aum values render text-only. Uses bcg_dark theme by default.
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c05_waterfall_cagr

C05 — Growth-contribution waterfall with CAGR row (Exhibit 4, p12).

![c05_waterfall_cagr 示例](examples/output/c05_waterfall_cagr.png)

数据：[完整示例](examples/c05.json) · [JSON spec](chartlib/specs/c05_waterfall_cagr.json) · [独立实现](charts/c05_waterfall_cagr.py)

Excel：**approximated/chart**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c05", "examples/c05.json", path="out/c05.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG Global Wealth Report 2026, Exhibit 4 (p12). Values transcribed from the public report." |
| $.items | array | 是 | 见样例 JSON |
| $.items[] | object | 是 | 见样例 JSON |
| $.items[].label | string | 否 | "India" |
| $.items[].value | number / null | 否 | 2.37 |
| $.items[].cagr | number / null | 否 | 12 |
| $.total_label | string | 否 | "Total emerging markets" |
| $.total | number / null | 否 | 6.89 |
| $.total_cagr | number / null | 否 | 8 |
| $.cagr_header | string | 否 | "CAGR 2025-2030" |
| $.value_decimals | integer | 否 | 2 |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `bar_width` | `0.62` | 旧 Matplotlib 布局中的柱宽 |
| `source` | `null` | 来源注释 |
| `rotate_labels` | `0` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C05 — Growth-contribution waterfall with CAGR row (Exhibit 4, p12).

Floating bars accumulate contributions into a total; dashed connectors;
first bar bright green, middle bars light gray, total dark green.
A CAGR text row is printed under the category labels.

Data schema:
{
  "items": [
    {"label": "India", "value": 2.37, "cagr": 12}, ...   # contributions
  ],
  "total_label": "Total emerging markets",
  "total": 6.89,                  # optional; default = sum of items
  "total_cagr": 8,                # optional
  "cagr_header": "CAGR 2025-2030",
  "value_decimals": 2
}
Negative contributions render downward (gray with dark edge).
None/NaN values are treated as 0 and labeled '-'.
```

</details>

已知差异：

- Explicit total is preserved
- total bar must use zero baseline rather than cumulative helper formulas.
- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c06_bubble_matrix

C06 — Growth x maturity bubble matrix (Exhibit 5, p13).

![c06_bubble_matrix 示例](examples/output/c06_bubble_matrix.png)

数据：[完整示例](examples/c06.json) · [JSON spec](chartlib/specs/c06_bubble_matrix.json) · [独立实现](charts/c06_bubble_matrix.py)

Excel：**native/chart**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c06", "examples/c06.json", path="out/c06.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG Global Wealth Report 2026, Exhibit 5 (p13). x/y positions reverse-engineered from PDF vector circle geome |
| $.x_bands | array | 否 | 见样例 JSON |
| $.x_bands[] | string | 是 | "Low" |
| $.y_bands | array | 否 | 见样例 JSON |
| $.y_bands[] | string | 是 | "Low (0%-5%)" |
| $.x_bounds | array | 否 | 见样例 JSON |
| $.x_bounds[] | number | 是 | 33 |
| $.y_bounds | array | 否 | 见样例 JSON |
| $.y_bounds[] | number | 是 | 25 |
| $.x_title | string | 否 | "MARKET MATURITY" |
| $.y_title | string | 否 | "FINANCIAL WEALTH GROWTH POTENTIAL CAGR (%, 2025-2030)" |
| $.size_legend | string | 否 | "Absolute size of market growth 2025-2030, US$ trillions (log scale)" |
| $.points | array | 是 | 见样例 JSON |
| $.points[] | object | 是 | 见样例 JSON |
| $.points[].label | string | 否 | "India" |
| $.points[].x | number / null | 否 | 66.6 |
| $.points[].y | number / null | 否 | 88.9 |
| $.points[].size | number / null | 否 | 2.37 |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `[9.5, 6.2]` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `bands` | `true` | 旧静态气泡图是否显示分带 |
| `size_scale` | `1.0` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |
| `label_size` | `null` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |
| `source` | `null` | 来源注释 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C06 — Growth x maturity bubble matrix (Exhibit 5, p13).

Qualitative 3x3 band matrix: x = market maturity (0-100), y = growth
potential (0-100); bubble AREA is log-scaled to absolute market size.
Band boundaries and labels are configurable; a continuous-axis mode is
available via bands=False.

Data schema:
{
  "points": [
    {"label": "India", "x": 66.6, "y": 88.9, "size": 2.37}, ...
  ],
  "x_bands": ["Low", "Medium", "High"],
  "y_bands": ["Low (0-5%)", "Medium (>5-9%)", "High (>9%)"],
  "x_bounds": [33, 66], "y_bounds": [25, 65],
  "x_title": "MARKET MATURITY",
  "y_title": "GROWTH POTENTIAL CAGR",
  "size_legend": "Absolute size of market growth, US$ (log scale)"
}
size > 0 required for log scaling; non-positive/NaN sizes get minimum radius.
```

</details>

已知差异：

- Bubble area uses the legacy logarithmic calibration
- band decorations and label nudging may differ.
- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.

## c07_roadmap_matrix

C07 — Stage x capability roadmap matrix (Exhibit 6, p14).

![c07_roadmap_matrix 示例](examples/output/c07_roadmap_matrix.png)

数据：[完整示例](examples/c07.json) · [JSON spec](chartlib/specs/c07_roadmap_matrix.json) · [独立实现](charts/c07_roadmap_matrix.py)

Excel：**approximated/worksheet**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c07", "examples/c07.json", path="out/c07.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "Structure replicates BCG Global Wealth Report 2026 Exhibit 6 (p14). Bullet texts are GENERICIZED example cont |
| $.stages | array | 是 | 见样例 JSON |
| $.stages[] | string | 是 | "Define target clients and build the basics" |
| $.rows | array | 是 | 见样例 JSON |
| $.rows[] | object | 是 | 见样例 JSON |
| $.rows[].capability | string | 否 | "Coverage model" |
| $.rows[].cells | array | 是 | 见样例 JSON |
| $.rows[].cells[] | array | 是 | 见样例 JSON |
| $.rows[].cells[][] | string | 是 | "Segment the retail client base" |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `wrap_width` | `30` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |
| `source` | `null` | 来源注释 |
| `column_colors` | `null` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |
| `progress_arrow` | `false` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C07 — Stage x capability roadmap matrix (Exhibit 6, p14).

Chevron-headed stage columns (dark -> bright -> neon green) crossed with
capability rows; each cell holds a bullet list. Pure-text schema, fully
parameterized (any number of stages/rows).

Data schema:
{
  "stages": ["Define target clients and build the basics",
             "Expand offering and scale client base",
             "Further differentiate clients ..."],
  "rows": [
    {"capability": "Coverage model",
     "cells": [["Segment retail client base", "Select top RMs"],
               ["Attract new WM clients", "..."],
               ["...", "..."]]}, ...
  ]
}
cells[i] is the bullet list for stage i; missing/empty cells render blank.
```

</details>

已知差异：

- Editable worksheet matrix
- chevron headers are simplified.
- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Information-layout view uses editable linked worksheet cells
- it is not an Excel chart object. Appended rows require regenerating this presentation layout
- source table remains editable.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c08_dot_matrix

C08 — Dot-size matrix table (Exhibit 7, p17).

![c08_dot_matrix 示例](examples/output/c08_dot_matrix.png)

数据：[完整示例](examples/c08.json) · [JSON spec](chartlib/specs/c08_dot_matrix.json) · [独立实现](charts/c08_dot_matrix.py)

Excel：**approximated/chart**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c08", "examples/c08.json", path="out/c08.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG Global Wealth Report 2026, Exhibit 7 (p17). Values transcribed from the public report; column order and c |
| $.columns | array | 是 | 见样例 JSON |
| $.columns[] | object | 是 | 见样例 JSON |
| $.columns[].label | string | 否 | "Mainland China" |
| $.columns[].color | string | 否 | "#0E3E1B" |
| $.rows | array | 是 | 见样例 JSON |
| $.rows[] | object | 是 | 见样例 JSON |
| $.rows[].metric | string | 否 | "% of businesses under founder leadership" |
| $.rows[].mode | string | 否 | "dot" |
| $.rows[].suffix | string | 否 | "%" |
| $.rows[].values | array | 是 | 见样例 JSON |
| $.rows[].values[] | number / null | 是 | 60 |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C08 — Dot-size matrix table (Exhibit 7, p17).

Columns = markets (each with its own color), rows = metrics.
"dot" rows encode value by dot DIAMETER (linear, like the original:
d_pt ~= value * 1.05); "text" rows print plain bold numbers.

Data schema:
{
  "columns": [
    {"label": "Mainland China", "color": "#0E3E1B"},   # color optional
    {"label": "Singapore"}, ...
  ],
  "rows": [
    {"metric": "% of businesses under founder leadership",
     "mode": "dot", "suffix": "%", "values": [60, 47, ...]},
    {"metric": "Median age of leadership",
     "mode": "text", "suffix": "", "values": [56, 71, ...]}
  ]
}
None/NaN values render as '-'. Default column colors follow the original
left-to-right assignment: ink, dark, bright, neon, pale, gray500, gray300.
```

</details>

已知差异：

- Diameter encoding is preserved as shared squared areas
- worksheet text rows are separate.
- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Information-layout view uses editable linked worksheet cells
- it is not an Excel chart object. Appended rows require regenerating this presentation layout
- source table remains editable.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c09_kpi_cards

C09 — KPI + six-card value infographic (Exhibit 9, p18/p21).

![c09_kpi_cards 示例](examples/output/c09_kpi_cards.png)

数据：[完整示例](examples/c09.json) · [JSON spec](chartlib/specs/c09_kpi_cards.json) · [独立实现](charts/c09_kpi_cards.py)

Excel：**approximated/worksheet**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c09", "examples/c09.json", path="out/c09.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "Layout replicates BCG Global Wealth Report 2026 Exhibit 9 (p18/p21). KPI ranges are reported figures; card de |
| $.kpis | array | 否 | 见样例 JSON |
| $.kpis[] | object | 是 | 见样例 JSON |
| $.kpis[].value | string | 否 | "10%-25%" |
| $.kpis[].label | string | 否 | "Improved conversion rate" |
| $.kpis[].note | string | 否 | "AI-powered lead scoring" |
| $.cards | array | 否 | 见样例 JSON |
| $.cards[] | object | 是 | 见样例 JSON |
| $.cards[].title | string | 否 | "Smarter targeting and retention" |
| $.cards[].body | string | 否 | "Predictive lead scoring, churn signals and next-best-action prompts make acquisition and retention systematic |
| $.cards[].tag | string | 否 | "Predictive, not reactive" |
| $.banner | string | 否 | "The compounding flywheel: efficiency gains fund better client experiences, which drive cross-sell and retenti |
| $.card_columns | integer | 否 | 3 |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |
| `body_width` | `40` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C09 — KPI + six-card value infographic (Exhibit 9, p18/p21).

Three bands: top KPI row (big green numbers), middle card grid
(title + body + green pill tag), bottom summary banner.
Fully text-parameterized; card count adapts (default 3 columns).

Data schema:
{
  "kpis":  [{"value": "10%-25%", "label": "Improved conversion rate",
             "note": "AI-powered lead scoring"}, ...],
  "cards": [{"title": "Smarter targeting and retention",
             "body": "ML-driven lead scoring ...",
             "tag": "Predictive, not reactive"}, ...],
  "banner": "The compounding flywheel: ...",
  "card_columns": 3
}
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Information-layout view uses editable linked worksheet cells
- it is not an Excel chart object. Appended rows require regenerating this presentation layout
- source table remains editable.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c10_value_chain_heatmap

C10 — Value-chain AI penetration heatmap matrix (Exhibit 10, p22).

![c10_value_chain_heatmap 示例](examples/output/c10_value_chain_heatmap.png)

数据：[完整示例](examples/c10.json) · [JSON spec](chartlib/specs/c10_value_chain_heatmap.json) · [独立实现](charts/c10_value_chain_heatmap.py)

Excel：**approximated/worksheet**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c10", "examples/c10.json", path="out/c10.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "Structure replicates BCG Global Wealth Report 2026 Exhibit 10 (p22). Stage names and task labels are generic  |
| $.unlock_label | string | 否 | "AI capacity unlock" |
| $.tier_labels | object | 否 | 见样例 JSON |
| $.tier_labels.primarily_ai | string | 否 | "Primarily AI (80%+ AI)" |
| $.tier_labels.ai_augmented | string | 否 | "AI-augmented (50%+ AI)" |
| $.tier_labels.top_opportunity | string | 否 | "Top opportunities" |
| $.tier_labels.human_led | string | 否 | "Human-led (10-20% AI)" |
| $.stages | array | 是 | 见样例 JSON |
| $.stages[] | object | 是 | 见样例 JSON |
| $.stages[].name | string | 否 | "Client acquisition" |
| $.stages[].unlock | string | 否 | "20%-25%" |
| $.stages[].cells | object | 否 | 见样例 JSON |
| $.stages[].cells.primarily_ai | string / null | 否 | "Campaign design & execution" |
| $.stages[].cells.ai_augmented | string / null | 否 | "Prospect discovery & lead scoring" |
| $.stages[].cells.top_opportunity | string / null | 否 | "Personalized outreach" |
| $.stages[].cells.human_led | string / null | 否 | "Relationship-based referrals" |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |
| `wrap_width` | `16` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |
| `show_legend` | `true` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C10 — Value-chain AI penetration heatmap matrix (Exhibit 10, p22).

Columns = value-chain stages (header shows stage name + capacity-unlock %).
Rows = 4 AI-penetration tiers, color-coded:
  primarily_ai   -> pale green  (#A8F0B8, dark text)
  ai_augmented   -> dark green  (#197A56, white text)
  top_opportunity-> bright green(#21BF61, white text + dot marker)
  human_led      -> light gray  (#D4D4D4, dark text)

Data schema:
{
  "stages": [
    {"name": "Client acquisition", "unlock": "20%-25%",
     "cells": {"primarily_ai": "Campaign design & execution",
               "ai_augmented": "Prospect discovery & lead scoring",
               "top_opportunity": "Personalized outreach",
               "human_led": "Relationship-based referrals"}}, ...
  ],
  "tier_labels": {"primarily_ai": "Primarily AI (80%+ AI)", ...},
  "unlock_label": "AI capacity unlock"
}
Missing cells render blank. Any number of stages works (auto column width).
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Information-layout view uses editable linked worksheet cells
- it is not an Excel chart object. Appended rows require regenerating this presentation layout
- source table remains editable.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c11_kpi_icon_stats

C11 — KPI icon stat cards (Retail Predictions poster, panel 01).

![c11_kpi_icon_stats 示例](examples/output/c11_kpi_icon_stats.png)

数据：[完整示例](examples/c11.json) · [JSON spec](chartlib/specs/c11_kpi_icon_stats.json) · [独立实现](charts/c11_kpi_icon_stats.py)

Excel：**approximated/worksheet**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c11", "examples/c11.json", path="out/c11.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG 2026 Retail Predictions infographic, panel 01 (public figures). Notes are genericized paraphrases; icons  |
| $.columns | integer | 否 | 3 |
| $.stats | array | 是 | 见样例 JSON |
| $.stats[] | object | 是 | 见样例 JSON |
| $.stats[].value | string | 否 | "25%" |
| $.stats[].label | string | 否 | "Employee time saved on manual tasks" |
| $.stats[].note | string | 否 | "Inventory checks, price updates, basic customer questions" |
| $.stats[].icon_color | string | 否 | "#FFE68F" |
| $.stats[].icon | string / null | 否 | "clock" |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |
| `note_width` | `26` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C11 — KPI icon stat cards (Retail Predictions poster, panel 01).

Big-number stat cards, each with a colored icon circle, metric label and
explanatory note. Horizontal row (or grid) of N stats.

Data schema:
{
  "stats": [
    {"value": "25%", "label": "Employee time saved on manual tasks",
     "note": "Inventory checks, price updates, basic customer questions",
     "icon_color": "#FFE68F", "icon": "clock"}, ...
  ],
  "columns": 3
}
icon: "clock" | "smile" | "cost" | any single character | None (plain circle).
Icons are simplified geometric glyphs (assumption: original line icons are
not extractable).
```

</details>

已知差异：

- Icons use editable text/worksheet decoration rather than original geometric glyphs.
- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Information-layout view uses editable linked worksheet cells
- it is not an Excel chart object. Appended rows require regenerating this presentation layout
- source table remains editable.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c12_before_after_bars

C12 — Before/after proportional bars (Retail Predictions poster, panel 02).

![c12_before_after_bars 示例](examples/output/c12_before_after_bars.png)

数据：[完整示例](examples/c12.json) · [JSON spec](chartlib/specs/c12_before_after_bars.json) · [独立实现](charts/c12_before_after_bars.py)

Excel：**native/chart**。HTML：**native**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c12", "examples/c12.json", path="out/c12.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG 2026 Retail Predictions infographic, panel 02; underlying figure from security firm ReliaQuest (public)." |
| $.caption | string | 否 | "Attackers' breakout time (initial access to compromising other devices)" |
| $.before | object | 是 | 见样例 JSON |
| $.before.label | string | 否 | "2024" |
| $.before.value | number / null | 否 | 48 |
| $.before.unit | string | 否 | "minutes" |
| $.after | object | 是 | 见样例 JSON |
| $.after.label | string | 否 | "mid-2025" |
| $.after.value | number / null | 否 | 18 |
| $.after.unit | string | 否 | "minutes" |
| $.direction | string | 否 | "down" |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `[7.5, 3.4]` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |
| `before_color` | `null` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |
| `after_color` | `null` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C12 — Before/after proportional bars (Retail Predictions poster, panel 02).

Two horizontal bars whose lengths are proportional to the values, with period
labels and a direction arrow between them (e.g. 48 minutes -> 18 minutes).

Data schema:
{
  "before": {"label": "2024", "value": 48, "unit": "minutes"},
  "after":  {"label": "mid-2025", "value": 18, "unit": "minutes"},
  "direction": "down",            # "down" | "up" | "auto"
  "caption": "Attackers' breakout time"
}
Colors default to warm gray (before) and pale green (after); override with
before_color / after_color. Values must be >= 0; NaN renders as 0-length.
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.

## c13_cohort_bars

C13 — Single-accent vertical bars (Retail Predictions panel 03; also covers

![c13_cohort_bars 示例](examples/output/c13_cohort_bars.png)

数据：[完整示例](examples/c13.json) · [JSON spec](chartlib/specs/c13_cohort_bars.json) · [独立实现](charts/c13_cohort_bars.py)

Excel：**native/chart**。HTML：**native**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c13", "examples/c13.json", path="out/c13.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG 2026 Retail Predictions infographic, panel 03; BCG Consumer Sentiment Survey Sep 2024, US only (public fi |
| $.items | array | 是 | 见样例 JSON |
| $.items[] | object | 是 | 见样例 JSON |
| $.items[].label | string | 否 | "Gen Z" |
| $.items[].sublabel | string | 否 | "(18-27)" |
| $.items[].value | number / null | 否 | 9 |
| $.color | string | 否 | "#F48067" |
| $.unit | string | 否 | "%" |
| $.legend | string | 否 | "Very uncomfortable" |
| $.highlight | integer / string / null | 否 | 见样例 JSON |
| $.muted_color | string | 否 | 见样例 JSON |
| $.benchmark | number / null | 否 | 见样例 JSON |
| $.benchmark_label | string | 否 | 见样例 JSON |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |
| `bar_width` | `0.55` | 旧 Matplotlib 布局中的柱宽 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C13 — Single-accent vertical bars (Retail Predictions panel 03; also covers
Payments TSR bars p7 and merchant-adoption bars p17).

Vertical bars with value labels and category labels below (optional sublabel).
Supports NEGATIVE values (bars extend below a zero baseline), an optional
`highlight` index (accent color, others muted), and a `benchmark` reference
line. One accent color by default.

Data schema:
{
  "items": [{"label": "Gen Z", "sublabel": "(18-27)", "value": 9}, ...],
  "color": "#F48067",
  "highlight": null,            # index -> that bar accent, others gray
  "muted_color": "#D4D4D4",
  "benchmark": null,            # numeric -> dashed reference line + label
  "benchmark_label": "S&P 500",
  "unit": "%",
  "legend": "Very uncomfortable"
}
None/NaN values render as '-' with no bar. Auto y-range spans negatives.
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.

## c14_donut_gauges

C14 — Donut progress gauges (Retail Predictions poster, panel 04).

![c14_donut_gauges 示例](examples/output/c14_donut_gauges.png)

数据：[完整示例](examples/c14.json) · [JSON spec](chartlib/specs/c14_donut_gauges.json) · [独立实现](charts/c14_donut_gauges.py)

Excel：**native/chart**。HTML：**native**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c14", "examples/c14.json", path="out/c14.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG 2026 Retail Predictions infographic, panel 04; figures from 2025 Adobe survey (77%) and Pew Research Cent |
| $.gauges | array | 是 | 见样例 JSON |
| $.gauges[] | object | 是 | 见样例 JSON |
| $.gauges[].value | number / null | 否 | 77 |
| $.gauges[].label | string | 否 | "Share of American ChatGPT users who treat the tool as a search engine" |
| $.gauges[].color | string | 否 | "#21BF61" |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |
| `inner_ratio` | `0.58` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |
| `caption_width` | `26` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C14 — Donut progress gauges (Retail Predictions poster, panel 04).

Row of N ring gauges: colored arc = percentage, light track = remainder,
big percentage in the center, wrapped caption below.

Data schema:
{
  "gauges": [
    {"value": 77, "label": "Share of American ChatGPT users ...",
     "color": "#21BF61"},
    {"value": 64, "label": "Share of US shoppers ...", "color": "#0977D7"}
  ]
}
Values clamped to 0-100; missing values display a dash. Colors cycle through
[green_bright, blue, coral, purple, orange] unless specified per gauge.
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.

## c15_highlight_ranked_bars

C15 — Ranked horizontal bars with top highlight (Retail poster, panel 05).

![c15_highlight_ranked_bars 示例](examples/output/c15_highlight_ranked_bars.png)

数据：[完整示例](examples/c15.json) · [JSON spec](chartlib/specs/c15_highlight_ranked_bars.json) · [独立实现](charts/c15_highlight_ranked_bars.py)

Excel：**native/chart**。HTML：**native**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c15", "examples/c15.json", path="out/c15.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG 2026 Retail Predictions infographic, panel 05; Quad / Harris Poll May 2025, % of US adults Feb 2025 (publ |
| $.items | array | 是 | 见样例 JSON |
| $.items[] | object | 是 | 见样例 JSON |
| $.items[].label | string | 否 | "In-store experience or events" |
| $.items[].value | number / null | 否 | 79 |
| $.highlight | integer / string / null | 否 | "max" |
| $.unit | string | 否 | "%" |
| $.sort | any | 否 | 见样例 JSON |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |
| `row_height` | `0.42` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C15 — Ranked horizontal bars with top highlight (Retail poster, panel 05).

Single-series horizontal ranking: the highlighted item (default: max value)
gets the bright accent color, all others a muted warm gray. Labels left,
values at bar ends.

Data schema:
{
  "items": [{"label": "In-store experience or events", "value": 79}, ...],
  "highlight": "max",        # "max" | integer index | null
  "unit": "%",
  "sort": false              # true -> sort descending by value
}
None/NaN values render as '-' with no bar.
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.

## c16_diverging_dual_panel

C16 — Diverging bars + companion metric panel (Retail poster, panel 06).

![c16_diverging_dual_panel 示例](examples/output/c16_diverging_dual_panel.png)

数据：[完整示例](examples/c16.json) · [JSON spec](chartlib/specs/c16_diverging_dual_panel.json) · [独立实现](charts/c16_diverging_dual_panel.py)

Excel：**approximated/chart**。HTML：**native**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c16", "examples/c16.json", path="out/c16.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG 2026 Retail Predictions infographic, panel 06; STI PopStats + Placer.ai captured trade areas, Oct 2024-Se |
| $.left_title | string | 否 | "Visits compared to previous year" |
| $.right_title | string | 否 | "Trade area median household income" |
| $.left_format | string | 否 | "{:+.1f}%" |
| $.right_format | string | 否 | "${:.1f}K" |
| $.categories | array | 是 | 见样例 JSON |
| $.categories[] | object | 是 | 见样例 JSON |
| $.categories[].label | string | 否 | "Traditional apparel" |
| $.categories[].color | string | 否 | "#21BF61" |
| $.categories[].diverging_value | number / null | 否 | -3.3 |
| $.categories[].companion_value | number / null | 否 | 81.7 |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |
| `row_height` | `0.42` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C16 — Diverging bars + companion metric panel (Retail poster, panel 06).

Left panel: diverging horizontal bars around a zero axis (negative left,
positive right). Right panel: same categories as aligned horizontal bars on
a warm-gray track (companion metric, e.g. median household income).
Each category keeps its own color across both panels.

Data schema:
{
  "categories": [
    {"label": "Traditional apparel", "color": "#21BF61",
     "diverging_value": -3.3, "companion_value": 81.7}, ...
  ],
  "left_title": "Visits compared to previous year",
  "right_title": "Trade area median household income",
  "left_format": "{:+.1f}%",
  "right_format": "${:.1f}K"
}
None/NaN diverging values render no bar; companion NaN renders track only.
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c17_adoption_matrix

C17 — AI adoption status matrix (AI in CPG & Retail, Exhibit 1).

![c17_adoption_matrix 示例](examples/output/c17_adoption_matrix.png)

数据：[完整示例](examples/c17.json) · [JSON spec](chartlib/specs/c17_adoption_matrix.json) · [独立实现](charts/c17_adoption_matrix.py)

Excel：**approximated/worksheet**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c17", "examples/c17.json", path="out/c17.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "Structure replicates AI in CPG & Retail (CGF x BCG) Exhibit 1. Case labels are public; per-case adoption stat |
| $.status_labels | object | 否 | 见样例 JSON |
| $.status_labels.few_started | string | 否 | "Few started" |
| $.status_labels.mostly_scaled | string | 否 | "Mostly scaled" |
| $.sections | array | 是 | 见样例 JSON |
| $.sections[] | object | 是 | 见样例 JSON |
| $.sections[].name | string | 是 | "CPG" |
| $.sections[].stages | array | 是 | 见样例 JSON |
| $.sections[].stages[] | object | 是 | 见样例 JSON |
| $.sections[].stages[].name | string | 是 | "Idea to Market" |
| $.sections[].stages[].cases | array | 是 | 见样例 JSON |
| $.sections[].stages[].cases[] | object | 是 | 见样例 JSON |
| $.sections[].stages[].cases[].label | string | 是 | "Insight to concept generation" |
| $.sections[].stages[].cases[].status | string | 是 | "few_started" |
| $.status_colors | any | 否 | 见样例 JSON |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |
| `chip_width` | `22` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C17 — AI adoption status matrix (AI in CPG & Retail, Exhibit 1).

Value-chain sections (e.g. CPG / RETAIL), each with stage rows; every stage
holds AI-use-case chips colored by adoption status (few_started / mostly_scaled).

Data schema:
{
  "sections": [
    {"name": "CPG",
     "stages": [
       {"name": "Idea to Market",
        "cases": [{"label": "Insight to concept generation", "status": "few_started"}, ...]},
       ...]},
    ...
  ],
  "status_labels": {"few_started": "Few started", "mostly_scaled": "Mostly scaled"},
  "status_colors": {"few_started": "#D4FDF3", "mostly_scaled": "#06E1AC"}
}
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Information-layout view uses editable linked worksheet cells
- it is not an Excel chart object. Appended rows require regenerating this presentation layout
- source table remains editable.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c18_maturity_stacked_bars

C18 — Maturity distribution 100% stacked bars (AI in CPG & Retail, Ex 2).

![c18_maturity_stacked_bars 示例](examples/output/c18_maturity_stacked_bars.png)

数据：[完整示例](examples/c18.json) · [JSON spec](chartlib/specs/c18_maturity_stacked_bars.json) · [独立实现](charts/c18_maturity_stacked_bars.py)

Excel：**native/chart**。HTML：**native**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c18", "examples/c18.json", path="out/c18.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "AI in CPG & Retail (CGF x BCG) Exhibit 2, public survey figures (April 2026, n=39)." |
| $.groups | array | 是 | 见样例 JSON |
| $.groups[] | object | 是 | 见样例 JSON |
| $.groups[].name | string | 是 | "CPG" |
| $.groups[].segments | array | 是 | 见样例 JSON |
| $.groups[].segments[] | object | 是 | 见样例 JSON |
| $.groups[].segments[].label | string | 是 | "Behind" |
| $.groups[].segments[].value | number / null | 是 | 6 |
| $.groups[].segments[].color | string | 否 | "#06E1AC" |
| $.segment_colors | any | 否 | 见样例 JSON |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |
| `bar_height` | `0.5` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C18 — Maturity distribution 100% stacked bars (AI in CPG & Retail, Ex 2).

Horizontal 100%-stacked bars, one per group, segments labeled with percentages.

Data schema:
{
  "groups": [
    {"name": "CPG", "segments": [
        {"label": "Behind", "value": 6, "color": "#06E1AC"},
        {"label": "Explorers", "value": 76, "color": "#1CA8AE"},
        {"label": "Scaling impact", "value": 18, "color": "#4A53BB"}]},
    ...
  ],
  "segment_colors": ["#06E1AC", "#1CA8AE", "#4A53BB"]   # fallback cycle
}
Values normalized to 100 per group; None/NaN -> 0.
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.

## c19_grouped_range_bars

C19 — Grouped range bars, light (AI in CPG & Retail, Exhibit 3).

![c19_grouped_range_bars 示例](examples/output/c19_grouped_range_bars.png)

数据：[完整示例](examples/c19.json) · [JSON spec](chartlib/specs/c19_grouped_range_bars.json) · [独立实现](charts/c19_grouped_range_bars.py)

Excel：**approximated/chart**。HTML：**native**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c19", "examples/c19.json", path="out/c19.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "AI in CPG & Retail (CGF x BCG) Exhibit 3, public bps estimates." |
| $.unit | string | 否 | "bps" |
| $.color | string | 否 | "#06E1AC" |
| $.groups | array | 是 | 见样例 JSON |
| $.groups[] | object | 是 | 见样例 JSON |
| $.groups[].name | string | 是 | "CPG" |
| $.groups[].items | array | 是 | 见样例 JSON |
| $.groups[].items[] | object | 是 | 见样例 JSON |
| $.groups[].items[].label | string | 否 | "Idea to market" |
| $.groups[].items[].min | number / null | 否 | 50 |
| $.groups[].items[].max | number / null | 否 | 90 |
| $.groups[].items[].text | string | 否 | 见样例 JSON |
| $.groups[].total | object | 否 | 见样例 JSON |
| $.groups[].total.label | string | 否 | "Total prize at scale today" |
| $.groups[].total.min | number / null | 否 | 220 |
| $.groups[].total.max | number / null | 否 | 350 |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |
| `row_height` | `0.4` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C19 — Grouped range bars, light (AI in CPG & Retail, Exhibit 3).

Horizontal min-max range bars grouped by section, with a total row and
optional text-only rows ("Too early to tell"). Light theme.

Data schema:
{
  "groups": [
    {"name": "CPG",
     "items": [{"label": "Idea to market", "min": 50, "max": 90},
               {"label": "GEO & Agentic commerce", "text": "Too early to tell"}],
     "total": {"label": "Total prize at scale today", "min": 220, "max": 350}},
    ...
  ],
  "unit": "bps",
  "color": "#06E1AC"
}
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c20_today_future_flow

C20 — Today -> Future process comparison (AI in CPG & Retail, Exhibit 6).

![c20_today_future_flow 示例](examples/output/c20_today_future_flow.png)

数据：[完整示例](examples/c20.json) · [JSON spec](chartlib/specs/c20_today_future_flow.json) · [独立实现](charts/c20_today_future_flow.py)

Excel：**approximated/worksheet**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c20", "examples/c20.json", path="out/c20.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "Structure replicates AI in CPG & Retail Exhibit 6. Step text is GENERICIZED example content (original prose i |
| $.left_label | string | 否 | "TODAY" |
| $.right_label | string | 否 | "FUTURE" |
| $.left | object | 是 | 见样例 JSON |
| $.left.title | string | 否 | "Manual, cadence-driven process" |
| $.left.steps | array | 是 | 见样例 JSON |
| $.left.steps[] | object | 是 | 见样例 JSON |
| $.left.steps[].title | string | 否 | "Cross-functional navigation" |
| $.left.steps[].body | string | 否 | "Teams align manually across functions on a fixed schedule." |
| $.right | object | 是 | 见样例 JSON |
| $.right.title | string | 否 | "Orchestrated, always-on model" |
| $.right.steps | array | 是 | 见样例 JSON |
| $.right.steps[] | object | 是 | 见样例 JSON |
| $.right.steps[].title | string | 否 | "Agent-optimized trade-offs" |
| $.right.steps[].body | string | 否 | "Agents continuously balance cross-functional trade-offs." |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `[11, 5.2]` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C20 — Today -> Future process comparison (AI in CPG & Retail, Exhibit 6).

Two columns (TODAY / FUTURE), each a vertical list of numbered steps, with a
central arrow indicating the shift. Keywords can be highlighted.

Data schema:
{
  "left":  {"title": "Manual, cadence-driven process",
            "steps": [{"title": "...", "body": "..."}, ...]},
  "right": {"title": "Orchestrated, always-on model",
            "steps": [{"title": "...", "body": "..."}, ...]},
  "left_label": "TODAY", "right_label": "FUTURE"
}
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Information-layout view uses editable linked worksheet cells
- it is not an Excel chart object. Appended rows require regenerating this presentation layout
- source table remains editable.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c21_tech_stack_layers

C21 — Technology stack layers (AI in CPG & Retail, Exhibit 7).

![c21_tech_stack_layers 示例](examples/output/c21_tech_stack_layers.png)

数据：[完整示例](examples/c21.json) · [JSON spec](chartlib/specs/c21_tech_stack_layers.json) · [独立实现](charts/c21_tech_stack_layers.py)

Excel：**approximated/worksheet**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c21", "examples/c21.json", path="out/c21.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "Structure replicates AI in CPG & Retail Exhibit 7. Layer names are functional; example tools and notes are GE |
| $.layers | array | 是 | 见样例 JSON |
| $.layers[] | object | 是 | 见样例 JSON |
| $.layers[].name | string | 是 | "Value creation & experience" |
| $.layers[].examples | string | 否 | "Customer-facing apps, engagement surfaces" |
| $.layers[].note | string | 否 | "Where differentiated value is delivered to customers." |
| $.layers[].color | string | 否 | "#23BE61" |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |
| `layer_height` | `0.9` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C21 — Technology stack layers (AI in CPG & Retail, Exhibit 7).

Horizontal colored layer bands (top -> bottom), each with a layer name,
example tools, and a right-side strategy note.

Data schema:
{
  "layers": [
    {"name": "Enterprise Orchestration", "examples": "...",
     "note": "...", "color": "#23BE61"}, ...
  ]
}
Colors cycle through [cgf_green, teal, indigo, ink, sand] if not given.
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Information-layout view uses editable linked worksheet cells
- it is not an Excel chart object. Appended rows require regenerating this presentation layout
- source table remains editable.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c22_booking_center_wide_table

C22 — Booking-center wide table with multi-year size trajectory

![c22_booking_center_wide_table 示例](examples/output/c22_booking_center_wide_table.png)

数据：[完整示例](examples/c22.json) · [JSON spec](chartlib/specs/c22_booking_center_wide_table.json) · [独立实现](charts/c22_booking_center_wide_table.py)

Excel：**approximated/worksheet**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c22", "examples/c22.json", path="out/c22.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG Global Wealth Report 2025, Exhibit 2 (p6). 2024/2029 sizes, growth, CAGR and top source are published; 20 |
| $.years | array | 否 | 见样例 JSON |
| $.years[] | string | 是 | "2019" |
| $.rows | array | 是 | 见样例 JSON |
| $.rows[] | object | 是 | 见样例 JSON |
| $.rows[].name | string | 否 | "Switzerland" |
| $.rows[].group | string | 否 | "mature" |
| $.rows[].sizes | object | 否 | 见样例 JSON |
| $.rows[].sizes.2019 | number / null | 否 | 2.3 |
| $.rows[].sizes.2024 | number / null | 否 | 2.7 |
| $.rows[].sizes.2029 | number / null | 否 | 3.4 |
| $.rows[].growth_abs | number / null | 否 | 154 |
| $.rows[].growth_pct | number / null | 否 | 6.0 |
| $.rows[].cagr | number / null | 否 | 4.6 |
| $.rows[].top_source | string | 否 | "Western Europe" |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |
| `row_height` | `0.46` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C22 — Booking-center wide table with multi-year size trajectory
(Global Wealth Report 2025, Exhibit 2).

Wide table: rank badge + center name + mini slope of sizes across years +
absolute growth ($B) + growth (%) + CAGR + top source region. Mature vs
growth markets are color-coded.

Data schema:
{
  "years": ["2019", "2024", "2029"],
  "rows": [
    {"name": "Switzerland", "group": "mature",
     "sizes": {"2019": 2.3, "2024": 2.7, "2029": 3.4},
     "growth_abs": 154, "growth_pct": 6.0, "cagr": 4.6,
     "top_source": "Western Europe"}, ...
  ]
}
sizes may omit years (slope uses whatever is present). None/NaN tolerated.
```

</details>

已知差异：

- Booking-center sparklines are represented by editable year columns.
- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Information-layout view uses editable linked worksheet cells
- it is not an Excel chart object. Appended rows require regenerating this presentation layout
- source table remains editable.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c23_flow_map

C23 — Capital flow map (Global Wealth Report 2025, Exhibit 3).

![c23_flow_map 示例](examples/output/c23_flow_map.png)

数据：[完整示例](examples/c23.json) · [JSON spec](chartlib/specs/c23_flow_map.json) · [独立实现](charts/c23_flow_map.py)

Excel：**approximated/chart**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c23", "examples/c23.json", path="out/c23.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG Global Wealth Report 2025, Exhibit 3 (p7). CAGR and 5-year inflow figures are published; node coordinates |
| $.inflow_unit | string | 否 | "bn" |
| $.nodes | array | 是 | 见样例 JSON |
| $.nodes[] | object | 是 | 见样例 JSON |
| $.nodes[].label | string | 是 | "US" |
| $.nodes[].x | number | 是 | 20 |
| $.nodes[].y | number | 是 | 62 |
| $.nodes[].cagr | number / null | 否 | 4.2 |
| $.nodes[].inflow | number / null | 否 | 331 |
| $.sources | array | 否 | 见样例 JSON |
| $.sources[] | object | 是 | 见样例 JSON |
| $.sources[].label | string | 是 | "Western Europe" |
| $.sources[].x | number | 是 | 44 |
| $.sources[].y | number | 是 | 84 |
| $.flows | array | 否 | 见样例 JSON |
| $.flows[] | object | 是 | 见样例 JSON |
| $.flows[].from | anyOf | 否 | 见样例 JSON |
| $.flows[].to | string | 否 | "US" |
| $.flows[].value | number / null | 否 | 119 |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `[11.5, 6.5]` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |
| `node_radius` | `4.2` | 静态节点半径，数据坐标单位 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C23 — Capital flow map (Global Wealth Report 2025, Exhibit 3).

Geographically-positioned booking-center bubbles (CAGR + 5-year inflow inside)
connected by curved flow arcs with value labels; source-region labels around.

ASSUMPTION: the original world-map silhouette is replaced by a plain light
band; node coordinates are parameterized (x, y in 0-100).

Data schema:
{
  "nodes": [{"label": "US", "x": 22, "y": 60, "cagr": 4.2, "inflow": 331}, ...],
  "flows": [{"from": [10, 40], "to": "US", "value": 119}, ...],
  "sources": [{"label": "Western Europe", "x": 48, "y": 72}, ...],
  "inflow_unit": "bn"
}
`from` may be a node label or an [x, y] point.
```

</details>

已知差异：

- Node coordinates are retained
- curved arrows are listed as editable flow records rather than Sankey widths.
- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Information-layout view uses editable linked worksheet cells
- it is not an Excel chart object. Appended rows require regenerating this presentation layout
- source table remains editable.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c24_growth_decomposition

C24 — Growth decomposition stacked bars + KPI circles

![c24_growth_decomposition 示例](examples/output/c24_growth_decomposition.png)

数据：[完整示例](examples/c24.json) · [JSON spec](chartlib/specs/c24_growth_decomposition.json) · [独立实现](charts/c24_growth_decomposition.py)

Excel：**approximated/chart**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c24", "examples/c24.json", path="out/c24.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG Global Wealth Report 2025, Exhibits 4 & 5 (p9/p11). Published shares. APAC M&A (2%) and LATAM splits are  |
| $.segment_labels | array | 否 | 见样例 JSON |
| $.segment_labels[] | string | 是 | "Organic growth" |
| $.columns | array | 是 | 见样例 JSON |
| $.columns[] | object | 是 | 见样例 JSON |
| $.columns[].name | string | 否 | "Overall" |
| $.columns[].total_growth | string | 否 | "+7.2% p.a." |
| $.columns[].segments | array | 是 | 见样例 JSON |
| $.columns[].segments[] | number / null | 是 | 28 |
| $.columns[].kpi | object | 否 | 见样例 JSON |
| $.columns[].kpi.size | string | 否 | "$191T" |
| $.columns[].kpi.cagr | string | 否 | "+6.2% p.a." |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |
| `bar_width` | `0.5` | 旧 Matplotlib 布局中的柱宽 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C24 — Growth decomposition stacked bars + KPI circles
(Global Wealth Report 2025, Exhibits 4 & 5).

N 100%-stacked columns (4 green-ramp segments: organic / new advisors / M&A /
market & FX), total growth above each, optional KPI circle (size + CAGR) on top.

Data schema:
{
  "segment_labels": ["Organic growth", "NNA from new advisors", "M&A", "Market and FX"],
  "columns": [
    {"name": "Overall", "total_growth": "+7.2% p.a.",
     "segments": [28, 31, 9, 32],
     "kpi": {"size": "$191T", "cagr": "+6.2% p.a."}}, ...
  ]
}
Segments normalized to 100; bottom->top order. Colors: green_neon, green_bright,
green_pale, green_dark (light->dark going up).
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Information-layout view uses editable linked worksheet cells
- it is not an Excel chart object. Appended rows require regenerating this presentation layout
- source table remains editable.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c25_driver_tree

C25 — NNA driver tree + lever cards (Global Wealth Report 2025, Exhibit 6).

![c25_driver_tree 示例](examples/output/c25_driver_tree.png)

数据：[完整示例](examples/c25.json) · [JSON spec](chartlib/specs/c25_driver_tree.json) · [独立实现](charts/c25_driver_tree.py)

Excel：**approximated/chart**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c25", "examples/c25.json", path="out/c25.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "Structure replicates BCG Global Wealth Report 2025 Exhibit 6 (p14). Tree percentages are published (illustrat |
| $.tree | object | 否 | 见样例 JSON |
| $.tree.nodes | array | 否 | 见样例 JSON |
| $.tree.nodes[] | object | 是 | 见样例 JSON |
| $.tree.nodes[].id | string | 否 | "nna" |
| $.tree.nodes[].label | string | 否 | "Net new assets" |
| $.tree.nodes[].value | string | 否 | "4%" |
| $.tree.nodes[].x | number | 否 | 0 |
| $.tree.nodes[].y | number | 否 | 2 |
| $.tree.edges | array | 否 | 见样例 JSON |
| $.tree.edges[] | array | 是 | 见样例 JSON |
| $.tree.edges[][] | string | 是 | "nna" |
| $.modules | array | 是 | 见样例 JSON |
| $.modules[] | object | 是 | 见样例 JSON |
| $.modules[].name | string | 是 | "Client acquisition" |
| $.modules[].levers | array | 是 | 见样例 JSON |
| $.modules[].levers[] | object | 是 | 见样例 JSON |
| $.modules[].levers[].id | string | 否 | "1.1" |
| $.modules[].levers[].text | string | 否 | "Invest in brand building to enhance trust and differentiation" |
| $.modules[].levers[].highlight | boolean | 否 | true |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `[12.5, 6.5]` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C25 — NNA driver tree + lever cards (Global Wealth Report 2025, Exhibit 6).

Left: a small numeric driver tree (nodes with % badges connected by edges).
Right: module cards, each a numbered lever list; highlighted levers get a
pale-green background.

Data schema:
{
  "tree": {
    "nodes": [{"id": "nna", "label": "Net new assets", "value": "4%", "x": 0, "y": 2},
              ...],
    "edges": [["nna", "existing"], ...]
  },
  "modules": [
    {"name": "Client acquisition",
     "levers": [{"id": "1.1", "text": "...", "highlight": true}, ...]}, ...
  ]
}
Tree x,y are abstract grid coords (auto-scaled). Lever text is parameterized.
```

</details>

已知差异：

- Tree links and lever cards use editable tables
- displayed node values are not computed parent totals.
- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Information-layout view uses editable linked worksheet cells
- it is not an Excel chart object. Appended rows require regenerating this presentation layout
- source table remains editable.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c26_forecast_stacked_cagr

C26 — Revenue forecast stacked columns + split CAGR circles

![c26_forecast_stacked_cagr 示例](examples/output/c26_forecast_stacked_cagr.png)

数据：[完整示例](examples/c26.json) · [JSON spec](chartlib/specs/c26_forecast_stacked_cagr.json) · [独立实现](charts/c26_forecast_stacked_cagr.py)

Excel：**approximated/chart**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c26", "examples/c26.json", path="out/c26.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG Global Payments Report 2026, Exhibit 1 (p6). Revenue splits and CAGR pairs reverse-engineered from PDF te |
| $.years | array | 否 | 见样例 JSON |
| $.years[] | string | 是 | "2019" |
| $.periods | array | 否 | 见样例 JSON |
| $.periods[] | string | 是 | "2019-2025" |
| $.regions | array | 是 | 见样例 JSON |
| $.regions[] | object | 是 | 见样例 JSON |
| $.regions[].name | string | 是 | "Global" |
| $.regions[].txn | array | 是 | 见样例 JSON |
| $.regions[].txn[] | number / null | 是 | 782 |
| $.regions[].non | array | 是 | 见样例 JSON |
| $.regions[].non[] | number / null | 是 | 499 |
| $.regions[].growth | array | 否 | 见样例 JSON |
| $.regions[].growth[] | number / null | 是 | 7 |
| $.regions[].cagr | array | 否 | 见样例 JSON |
| $.regions[].cagr[] | array | 是 | 见样例 JSON |
| $.regions[].cagr[][] | number / null | 是 | 8 |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |
| `row_height` | `1.0` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C26 — Revenue forecast stacked columns + split CAGR circles
(Global Payments Report 2026, Exhibit 1).

Per region: three stacked columns (e.g. 2019 / 2025 / 2030) split into
transaction (green) and non-transaction (gray) revenues, total above each,
growth-% arrows between columns, and two split half-circle CAGR gauges
(upper = non-transaction, lower = transaction) for the two periods.

Data schema:
{
  "years": ["2019", "2025", "2030"],
  "periods": ["2019-2025", "2025-2030"],
  "regions": [
    {"name": "Global",
     "txn": [782, 1200, 1532], "non": [499, 770, 1034],
     "growth": [7, 5],
     "cagr": [[8, 7], [6, 5]]},   # each pair = [upper(non), lower(txn)]
    ...
  ]
}
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Information-layout view uses editable linked worksheet cells
- it is not an Excel chart object. Appended rows require regenerating this presentation layout
- source table remains editable.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c27_tsr_index_lines

C27 — Indexed multi-line TSR benchmark (Global Payments Report 2026, Ex 3).

![c27_tsr_index_lines 示例](examples/output/c27_tsr_index_lines.png)

数据：[完整示例](examples/c27.json) · [JSON spec](chartlib/specs/c27_tsr_index_lines.json) · [独立实现](charts/c27_tsr_index_lines.py)

Excel：**approximated/chart**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c27", "examples/c27.json", path="out/c27.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG Global Payments Report 2026, Exhibit 3 (p13). Index values reverse-engineered from PDF line geometry (Jun |
| $.base_label | string | 否 | "TSR INDEX: JUNE 2022 = 100" |
| $.periods | array | 是 | 见样例 JSON |
| $.periods[] | string | 是 | "June 2022" |
| $.series | array | 是 | 见样例 JSON |
| $.series[] | object | 是 | 见样例 JSON |
| $.series[].name | string | 是 | "Buy now, pay later" |
| $.series[].color | string | 否 | "#038C8C" |
| $.series[].values | array | 是 | 见样例 JSON |
| $.series[].values[] | number / null | 是 | 100 |
| $.series[].annual_tsr | number / null | 否 | 88 |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `[12, 6.2]` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C27 — Indexed multi-line TSR benchmark (Global Payments Report 2026, Ex 3).

Multi-series line chart rebased to 100 at the first period, with a right-side
legend table listing each series' average annual TSR (%). Custom series colors.

Data schema:
{
  "base_label": "TSR INDEX: JUNE 2022 = 100",
  "periods": ["June 2022", "June 2023", "June 2024", "June 2025", "June 2026"],
  "series": [
    {"name": "Buy now, pay later", "color": "#038C8C",
     "values": [100, 86, 276, 1545, 1287], "annual_tsr": 88}, ...
  ]
}
Values are index levels (already rebased). None/NaN points are skipped.
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Information-layout view uses editable linked worksheet cells
- it is not an Excel chart object. Appended rows require regenerating this presentation layout
- source table remains editable.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c28_battleground_matrix

C28 — Battleground stat matrix (Global Payments Report 2026, Exhibit 5).

![c28_battleground_matrix 示例](examples/output/c28_battleground_matrix.png)

数据：[完整示例](examples/c28.json) · [JSON spec](chartlib/specs/c28_battleground_matrix.json) · [独立实现](charts/c28_battleground_matrix.py)

Excel：**approximated/worksheet**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c28", "examples/c28.json", path="out/c28.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "Structure replicates BCG Global Payments Report 2026 Exhibit 5 (p19). Statistics (~44%/~79%/~73%) are publish |
| $.columns | array | 否 | 见样例 JSON |
| $.columns[] | string | 是 | "BATTLEGROUND" |
| $.rows | array | 是 | 见样例 JSON |
| $.rows[] | object | 是 | 见样例 JSON |
| $.rows[].name | string | 否 | "Core performance" |
| $.rows[].stat | string | 否 | "~44%" |
| $.rows[].why | string | 否 | "of merchants have switched or added an acquirer in the past five years; about half benchmark performance annu |
| $.rows[].prove | string | 否 | "Higher authorization, stronger reliability, cleaner integration, better dashboards, and consistent omnichanne |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `[12, 5.0]` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C28 — Battleground stat matrix (Global Payments Report 2026, Exhibit 5).

Rows = battlegrounds, each with a big percentage stat plus two text columns
(why it matters now / what providers must prove). Pale-green row bands.

Data schema:
{
  "columns": ["BATTLEGROUND", "WHY IT MATTERS NOW", "WHAT PROVIDERS HAVE TO PROVE"],
  "rows": [
    {"name": "Core performance", "stat": "~44%",
     "why": "...", "prove": "..."}, ...
  ]
}
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Information-layout view uses editable linked worksheet cells
- it is not an Excel chart object. Appended rows require regenerating this presentation layout
- source table remains editable.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c29_diverging_sentiment_bars

C29 — Diverging sentiment bars + net summary blocks (Global Consumer Radar

![c29_diverging_sentiment_bars 示例](examples/output/c29_diverging_sentiment_bars.png)

数据：[完整示例](examples/c29.json) · [JSON spec](chartlib/specs/c29_diverging_sentiment_bars.json) · [独立实现](charts/c29_diverging_sentiment_bars.py)

Excel：**approximated/chart**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c29", "examples/c29.json", path="out/c29.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG Global Consumer Radar (Nov 2025), p2. Public survey figures." |
| $.left_label | string | 否 | "DISAGREE" |
| $.right_label | string | 否 | "AGREE" |
| $.left_color | string | 否 | "#C4B5A4" |
| $.right_color | string | 否 | "#21BF61" |
| $.rows | array | 是 | 见样例 JSON |
| $.rows[] | object | 是 | 见样例 JSON |
| $.rows[].label | string | 否 | "France" |
| $.rows[].group | string | 否 | "Developed markets" |
| $.rows[].left | number / null | 否 | 5 |
| $.rows[].right | number / null | 否 | 72 |
| $.summary | array | 否 | 见样例 JSON |
| $.summary[] | object | 是 | 见样例 JSON |
| $.summary[].label | string | 否 | "Developed markets" |
| $.summary[].value | string | 否 | "50%" |
| $.summary[].color | string | 否 | "#D82216" |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |
| `row_height` | `0.42` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C29 — Diverging sentiment bars + net summary blocks (Global Consumer Radar
p2/p3). Horizontal diverging bars around a center axis (left opinion vs right
opinion), grouped by market tier with a dashed separator, plus right-side big
net-percentage / change blocks.

Data schema:
{
  "rows": [{"label": "France", "group": "Developed markets", "left": 5, "right": 72}, ...],
  "left_label": "DISAGREE", "right_label": "AGREE",
  "left_color": "#C4B5A4", "right_color": "#21BF61",
  "summary": [{"label": "Developed markets", "value": "50%", "color": "#D82216"},
              {"label": "Developing markets", "value": "22%", "color": "#F48067"}]
}
left/right are percentages (0-100). Groups separated by a dashed line.
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Information-layout view uses editable linked worksheet cells
- it is not an Excel chart object. Appended rows require regenerating this presentation layout
- source table remains editable.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c30_grouped_period_bars

C30 — Multi-period grouped bars + summary blocks (Consumer Radar p4/p7;

![c30_grouped_period_bars 示例](examples/output/c30_grouped_period_bars.png)

数据：[完整示例](examples/c30.json) · [JSON spec](chartlib/specs/c30_grouped_period_bars.json) · [独立实现](charts/c30_grouped_period_bars.py)

Excel：**approximated/chart**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c30", "examples/c30.json", path="out/c30.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG Global Consumer Radar (Sep 2024 / Nov 2025), p4. Public survey figures." |
| $.periods | array | 是 | 见样例 JSON |
| $.periods[] | string | 是 | "September 2024" |
| $.period_colors | array | 否 | 见样例 JSON |
| $.period_colors[] | string | 是 | "#197A56" |
| $.items | array | 是 | 见样例 JSON |
| $.items[] | object | 是 | 见样例 JSON |
| $.items[].label | string | 否 | "France" |
| $.items[].values | array | 是 | 见样例 JSON |
| $.items[].values[] | number / null | 是 | 3 |
| $.summary | array | 否 | 见样例 JSON |
| $.summary[] | object | 是 | 见样例 JSON |
| $.summary[].label | string | 否 | "Developed countries" |
| $.summary[].value | string | 否 | "84%" |
| $.summary[].color | string | 否 | "#D82216" |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |
| `bar_width` | `0.3` | 旧 Matplotlib 布局中的柱宽 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C30 — Multi-period grouped bars + summary blocks (Consumer Radar p4/p7;
AI Value Gap p6). Vertical bars grouped by category, one bar per period
(green ramp), optional highlight box + growth badge, optional bottom summary
blocks.

Data schema:
{
  "periods": ["Sep 2024", "Nov 2025"],
  "period_colors": ["#197A56", "#21BF61"],
  "items": [{"label": "France", "values": [3, 28], "highlight": false,
             "growth": "+50%"}, ...],
  "summary": [{"label": "Developed countries", "value": "84%", "color": "#D82216"}, ...]
}
None/NaN values skipped. Auto y-range.
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Information-layout view uses editable linked worksheet cells
- it is not an Excel chart object. Appended rows require regenerating this presentation layout
- source table remains editable.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c31_category_heatmap

C31 — Binary category heatmap (Global Consumer Radar p5).

![c31_category_heatmap 示例](examples/output/c31_category_heatmap.png)

数据：[完整示例](examples/c31.json) · [JSON spec](chartlib/specs/c31_category_heatmap.json) · [独立实现](charts/c31_category_heatmap.py)

Excel：**approximated/worksheet**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c31", "examples/c31.json", path="out/c31.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG Global Consumer Radar (Nov 2025), p5. Binary matrix reverse-engineered exactly from PDF vector cell fills |
| $.row_labels | array | 是 | 见样例 JSON |
| $.row_labels[] | string | 是 | "House or apartment rental" |
| $.cols | array | 是 | 见样例 JSON |
| $.cols[] | object | 是 | 见样例 JSON |
| $.cols[].label | string | 否 | "France" |
| $.cols[].group | string | 否 | "Developed countries" |
| $.matrix | array | 是 | 见样例 JSON |
| $.matrix[] | array | 是 | 见样例 JSON |
| $.matrix[][] | integer | 是 | 1 |
| $.increase_color | string | 否 | "#A8F0B8" |
| $.decrease_color | string | 否 | "#DFD7CD" |
| $.increase_label | string | 否 | "Categories with net increase in spending" |
| $.decrease_label | string | 否 | "Categories with net decrease in spending" |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |
| `cell_pad` | `0.06` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C31 — Binary category heatmap (Global Consumer Radar p5).

Rows = categories, columns = markets (grouped, e.g. developed / developing).
Each cell is binary: net increase (pale green) or net decrease (warm gray).
No cell numbers; group brackets under the columns.

Data schema:
{
  "row_labels": ["House or apartment rental", ...],
  "cols": [{"label": "France", "group": "Developed countries"}, ...],
  "matrix": [[1,1,...], ...],     # 1 = increase, 0 = decrease
  "increase_color": "#A8F0B8", "decrease_color": "#DFD7CD",
  "increase_label": "Categories with net increase in spending",
  "decrease_label": "Categories with net decrease in spending"
}
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Information-layout view uses editable linked worksheet cells
- it is not an Excel chart object. Appended rows require regenerating this presentation layout
- source table remains editable.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c32_donut_matrix

C32 — Donut gauge matrix (Global Consumer Radar p8).

![c32_donut_matrix 示例](examples/output/c32_donut_matrix.png)

数据：[完整示例](examples/c32.json) · [JSON spec](chartlib/specs/c32_donut_matrix.json) · [独立实现](charts/c32_donut_matrix.py)

Excel：**approximated/chart**。HTML：**native**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c32", "examples/c32.json", path="out/c32.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG Global Consumer Radar (Nov 2025), p8. Public survey figures; values transcribed column-major from PDF tex |
| $.row_labels | array | 是 | 见样例 JSON |
| $.row_labels[] | string | 是 | "Concerned about sustainability in category" |
| $.col_labels | array | 是 | 见样例 JSON |
| $.col_labels[] | string | 是 | "Nonalcoholic beverages" |
| $.values | array | 是 | 见样例 JSON |
| $.values[] | array | 是 | 见样例 JSON |
| $.values[][] | number / null | 是 | 54 |
| $.color | string | 否 | "#21BF61" |
| $.track | string | 否 | "#E7E1DA" |
| $.action_labels | array | 否 | 见样例 JSON |
| $.action_labels[] | string | 是 | "LESS ACTION" |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C32 — Donut gauge matrix (Global Consumer Radar p8).

Grid of donut gauges: rows = stages, columns = categories. Each cell shows a
ring (green arc + tan track) with the percentage in the center. Row labels on
the left; a LESS -> MORE ACTION arrow along the bottom.

Data schema:
{
  "row_labels": ["Concerned about sustainability", "Adopting behaviors",
                 "Acting by purchasing", "Paying stated premium"],
  "col_labels": ["Nonalcoholic beverages", "Home appliances", ...],
  "values": [[54,63,...], [42,42,...], ...],   # rows x cols, 0-100
  "color": "#21BF61", "track": "#E7E1DA",
  "action_labels": ["LESS ACTION", "MORE ACTION"]
}
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c33_value_multiples

C33 — Value multiples bars (AI Value Gap, Exhibit 1 right panel).

![c33_value_multiples 示例](examples/output/c33_value_multiples.png)

数据：[完整示例](examples/c33.json) · [JSON spec](chartlib/specs/c33_value_multiples.json) · [独立实现](charts/c33_value_multiples.py)

Excel：**approximated/chart**。HTML：**native**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c33", "examples/c33.json", path="out/c33.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG Build for the Future 2025, Exhibit 1 (right panel). Published multiples (future-built vs laggards)." |
| $.unit | string | 否 | "x" |
| $.color | string | 否 | "#21BF61" |
| $.baseline_label | string | 否 | "Future-built vs. laggards" |
| $.items | array | 是 | 见样例 JSON |
| $.items[] | object | 是 | 见样例 JSON |
| $.items[].label | string | 否 | "Revenue growth" |
| $.items[].multiple | number / null | 否 | 1.7 |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |
| `row_height` | `0.5` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C33 — Value multiples bars (AI Value Gap, Exhibit 1 right panel).

Horizontal bars showing how many times (Nx) future-built firms outperform
laggards on each metric. Bar length proportional to the multiple; "Nx" label
at the bar end.

Data schema:
{
  "items": [{"label": "Revenue growth", "multiple": 1.7},
            {"label": "Three-year TSR", "multiple": 3.6}, ...],
  "unit": "x", "color": "#21BF61",
  "baseline_label": "Future-built vs. laggards"
}
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c34_value_decomposition

C34 — Value decomposition, core vs support (AI Value Gap, Exhibit 3).

![c34_value_decomposition 示例](examples/output/c34_value_decomposition.png)

数据：[完整示例](examples/c34.json) · [JSON spec](chartlib/specs/c34_value_decomposition.json) · [独立实现](charts/c34_value_decomposition.py)

Excel：**approximated/chart**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c34", "examples/c34.json", path="out/c34.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG Build for the Future 2025, Exhibit 3 (p7). Published distribution of AI value potential across functions  |
| $.groups | array | 是 | 见样例 JSON |
| $.groups[] | object | 是 | 见样例 JSON |
| $.groups[].name | string | 是 | "Core business" |
| $.groups[].total | number / null | 否 | 70 |
| $.groups[].color | string | 否 | "#197A56" |
| $.groups[].segments | array | 是 | 见样例 JSON |
| $.groups[].segments[] | object | 是 | 见样例 JSON |
| $.groups[].segments[].label | string | 是 | "R&D and innovation" |
| $.groups[].segments[].value | number / null | 是 | 15 |
| $.changes | array | 否 | 见样例 JSON |
| $.changes[] | object | 是 | 见样例 JSON |
| $.changes[].label | string | 否 | "Total core" |
| $.changes[].delta | number / null | 否 | 8 |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `[12, 5.6]` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C34 — Value decomposition, core vs support (AI Value Gap, Exhibit 3).

A horizontal 100% decomposition split into groups (e.g. Core business green
ramp / Support functions tan). Each function segment is labeled with its %;
group total badges (70% / 30%) and change-vs-prior badges (+8 pp / -8 pp).

Data schema:
{
  "groups": [
    {"name": "Core business", "total": 70, "color": "#197A56",
     "segments": [{"label": "R&D and innovation", "value": 15}, ...]},
    {"name": "Support functions", "total": 30, "color": "#C4B5A4",
     "segments": [{"label": "IT", "value": 13}, ...]}
  ],
  "changes": [{"label": "Total core", "delta": 8}, {"label": "Total support", "delta": -8}]
}
Segment values normalized within the whole (sum ~100). Change badges: green
pill for positive, red outline for negative.
```

</details>

已知差异：

- Whole-decomposition shares are shown as editable bars
- rounded source group totals remain independent annotations.
- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Information-layout view uses editable linked worksheet cells
- it is not an Excel chart object. Appended rows require regenerating this presentation layout
- source table remains editable.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c35_workflow_impact_table

C35 — Workflow impact table (AI Value Gap, Exhibit 4).

![c35_workflow_impact_table 示例](examples/output/c35_workflow_impact_table.png)

数据：[完整示例](examples/c35.json) · [JSON spec](chartlib/specs/c35_workflow_impact_table.json) · [独立实现](charts/c35_workflow_impact_table.py)

Excel：**approximated/chart**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c35", "examples/c35.json", path="out/c35.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG Build for the Future 2025, Exhibit 4 (p9). Published workflow adoption and self-reported impact; AI-type  |
| $.industry_colors | array | 否 | 见样例 JSON |
| $.industry_colors[] | string | 是 | "#197A56" |
| $.rows | array | 是 | 见样例 JSON |
| $.rows[] | object | 是 | 见样例 JSON |
| $.rows[].industry | string | 否 | "Technology" |
| $.rows[].workflow | string | 否 | "Product ideation, development & insights" |
| $.rows[].ai_type | object | 否 | 见样例 JSON |
| $.rows[].ai_type.predictive | number / null | 否 | 60 |
| $.rows[].ai_type.genai | number / null | 否 | 40 |
| $.rows[].adoption | number / null | 否 | 20 |
| $.rows[].impact_current | number / null | 否 | 20 |
| $.rows[].impact_expected | number / null | 否 | 33 |
| $.rows[].kpi | string | 否 | "Revenue gains" |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |
| `row_height` | `0.7` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C35 — Workflow impact table (AI Value Gap, Exhibit 4).

Multi-metric rows: industry color band + workflow name + AI-type mini pie
(predictive green / generative dark) + adoption progress bar (%) + impact
dumbbell (current -> expected dots) + KPI text.

Data schema:
{
  "rows": [
    {"industry": "Technology", "workflow": "Product ideation & insights",
     "ai_type": {"predictive": 70, "genai": 30},
     "adoption": 20, "impact_current": 20, "impact_expected": 33,
     "kpi": "Revenue gains"}, ...
  ],
  "industry_colors": ["#197A56", "#21BF61"]
}
```

</details>

已知差异：

- Mixed pie/bar/dumbbell row layout is decomposed into editable tables and chart panels.
- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Information-layout view uses editable linked worksheet cells
- it is not an Excel chart object. Appended rows require regenerating this presentation layout
- source table remains editable.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c36_stage_distribution

C36 — Adoption-stage distribution comparison (AI Value Gap, Exhibit 8).

![c36_stage_distribution 示例](examples/output/c36_stage_distribution.png)

数据：[完整示例](examples/c36.json) · [JSON spec](chartlib/specs/c36_stage_distribution.json) · [独立实现](charts/c36_stage_distribution.py)

Excel：**approximated/chart**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c36", "examples/c36.json", path="out/c36.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG Build for the Future 2025, Exhibit 8 (p14). Published stage distributions and deployment totals." |
| $.stages | array | 是 | 见样例 JSON |
| $.stages[] | string | 是 | "Not adopted" |
| $.series | array | 是 | 见样例 JSON |
| $.series[] | object | 是 | 见样例 JSON |
| $.series[].name | string | 是 | "Future-built" |
| $.series[].values | array | 是 | 见样例 JSON |
| $.series[].values[] | number / null | 是 | 3 |
| $.series[].color | string | 否 | "#21BF61" |
| $.series[].deployed_total | string | 否 | "62%" |
| $.annotation | string | 否 | "Average months to fully deploy: 9-12 (future-built) vs 12-18 (laggards)" |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `[11, 5.4]` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C36 — Adoption-stage distribution comparison (AI Value Gap, Exhibit 8).

Area/line distribution across adoption stages (Not adopted -> Planned -> Pilot
-> Scaling -> Fully deployed) for two cohorts (future-built green vs laggards
tan), with deployed-total annotations and an optional side note.

Data schema:
{
  "stages": ["Not adopted", "Planned", "Pilot", "Scaling", "Fully deployed"],
  "series": [
    {"name": "Future-built", "values": [3, 8, 27, 42, 20],
     "color": "#21BF61", "deployed_total": "62%"},
    {"name": "Laggards", "values": [23, 34, 31, 11, 1],
     "color": "#C4B5A4", "deployed_total": "12%"}
  ],
  "annotation": "Months to fully deploy: 9-12 vs 12-18"
}
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Information-layout view uses editable linked worksheet cells
- it is not an Excel chart object. Appended rows require regenerating this presentation layout
- source table remains editable.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c37_iceberg_challenges

C37 — Iceberg model + challenge bars (AI Value Gap, Exhibit 10).

![c37_iceberg_challenges 示例](examples/output/c37_iceberg_challenges.png)

数据：[完整示例](examples/c37.json) · [JSON spec](chartlib/specs/c37_iceberg_challenges.json) · [独立实现](charts/c37_iceberg_challenges.py)

Excel：**approximated/chart**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c37", "examples/c37.json", path="out/c37.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "BCG Build for the Future 2025, Exhibit 10 (p18). Published iceberg split and challenge percentages; highlight |
| $.iceberg | array | 否 | 见样例 JSON |
| $.iceberg[] | object | 是 | 见样例 JSON |
| $.iceberg[].label | string | 否 | "Algorithms" |
| $.iceberg[].pct | number / null | 否 | 10 |
| $.iceberg[].zone | string | 否 | "above" |
| $.challenges | array | 否 | 见样例 JSON |
| $.challenges[] | object | 是 | 见样例 JSON |
| $.challenges[].label | string | 否 | "No expertise with unstructured data" |
| $.challenges[].value | number / null | 否 | 79 |
| $.challenges[].highlight | boolean | 否 | true |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `[12.5, 6.2]` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C37 — Iceberg model + challenge bars (AI Value Gap, Exhibit 10).

Left: an iceberg split into zones (above water = algorithms/technology, below
water = people/organization/processes) with percentage labels. Right: ranked
horizontal bars of key challenges, two-color (highlight vs muted).

Data schema:
{
  "iceberg": [{"label": "Algorithms", "pct": 10, "zone": "above"},
              {"label": "Technology", "pct": 20, "zone": "above"},
              {"label": "People, organization & processes", "pct": 70, "zone": "below"}],
  "challenges": [{"label": "Scalable stack", "value": 72, "highlight": true}, ...],
  "waterline_label": "Visible vs. hidden roadblocks"
}
```

</details>

已知差异：

- Iceberg outline is represented by editable zone/percentage records, not an area-proportional chart.
- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Information-layout view uses editable linked worksheet cells
- it is not an Excel chart object. Appended rows require regenerating this presentation layout
- source table remains editable.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c38_marimekko

C38 — Marimekko / variable-width stacked columns (Global Trade 2026, Ex22).

![c38_marimekko 示例](examples/output/c38_marimekko.png)

数据：[完整示例](examples/c38.json) · [JSON spec](chartlib/specs/c38_marimekko.json) · [独立实现](charts/c38_marimekko.py)

Excel：**approximated/chart**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c38", "examples/c38.json", path="out/c38.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "Synthetic example created for v2 API validation; not transcribed report data." |
| $.panels | array | 是 | 见样例 JSON |
| $.panels[] | object | 是 | 见样例 JSON |
| $.panels[].name | string | 否 | "Synthetic exports" |
| $.panels[].columns | array | 是 | 见样例 JSON |
| $.panels[].columns[] | object | 是 | 见样例 JSON |
| $.panels[].columns[].label | string | 是 | "Market A" |
| $.panels[].columns[].total | number | 是 | 120 |
| $.panels[].columns[].growth | number / null | 否 | 8 |
| $.panels[].columns[].segments | array | 是 | 见样例 JSON |
| $.panels[].columns[].segments[] | object | 是 | 见样例 JSON |
| $.panels[].columns[].segments[].label | string | 是 | "Partner A" |
| $.panels[].columns[].segments[].value | number / null | 是 | 25 |
| $.panels[].columns[].segments[].color | string | 否 | "#061F79" |
| $.segment_order | array | 否 | 见样例 JSON |
| $.segment_order[] | string | 是 | "Partner A" |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |
| `panel_gap` | `0.06` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C38 — Marimekko / variable-width stacked columns (Global Trade 2026, Ex22).

Column WIDTH is proportional to a total (e.g. total trade $B); each column is
stacked with segments proportional to shares (e.g. trade by partner). Supports
multiple panels (e.g. Exports / Imports). Growth % above each column, total
badge below.

Data schema:
{
  "panels": [
    {"name": "Exports",
     "columns": [
       {"label": "Singapore", "total": 549, "growth": 13,
        "segments": [{"label": "United States", "value": 21, "color": "#061F79"},
                     {"label": "China (mainland)", "value": 31, "color": "#9C217D"}, ...]},
       ...]},
    ...
  ],
  "width_by": "total",
  "segment_order": ["United States", "China (mainland)", "ASEAN", "Rest of Asia-Pacific", "Rest of world"]
}
Segment values normalized to 100 within each column. Column width ∝ total.
```

</details>

已知差异：

- Excel equal-width stacked-column approximation cannot preserve variable-width Marimekko geometry
- raw totals and widths remain editable.
- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
- Prepared numerical values are preserved
- custom annotations, layout and decorative geometry may differ from the Matplotlib original. See linked data and view details.

## c39_small_multiples

C39 — Small-multiples grid (State of Fashion 2026, p130).

![c39_small_multiples 示例](examples/output/c39_small_multiples.png)

数据：[完整示例](examples/c39.json) · [JSON spec](chartlib/specs/c39_small_multiples.json) · [独立实现](charts/c39_small_multiples.py)

Excel：**native/chart**。HTML：**approximated**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c39", "examples/c39.json", path="out/c39.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "Synthetic example created for v2 API validation; not transcribed report data." |
| $.columns | integer | 否 | 2 |
| $.bubble_threshold | number | 否 | 50 |
| $.panels | array | 是 | 见样例 JSON |
| $.panels[] | object | 是 | 见样例 JSON |
| $.panels[].title | string | 否 | "Synthetic segment A" |
| $.panels[].categories | array | 是 | 见样例 JSON |
| $.panels[].categories[] | string | 是 | "2024" |
| $.panels[].bars | array | 是 | 见样例 JSON |
| $.panels[].bars[] | number / null | 是 | 100 |
| $.panels[].bubbles | array | 否 | 见样例 JSON |
| $.panels[].bubbles[] | number / null | 是 | 55 |
| $.panels[].changes | array | 否 | 见样例 JSON |
| $.panels[].changes[] | string | 是 | "+20%" |
| $.bar_color | any | 否 | 见样例 JSON |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C39 — Small-multiples grid (State of Fashion 2026, p130).

A row (or grid) of independent mini panels sharing the x categories. Each panel
draws bars (e.g. an index) plus optional bubble markers (e.g. share of value
creators) and change-rate labels. Bubbles above a threshold are green, otherwise
gray with an X.

Data schema:
{
  "panels": [
    {"title": "Luxury", "categories": ["2023", "2024", "2025E"],
     "bars": [102, 65, 59], "bubbles": [59, 46, 42],
     "changes": ["-36%", "-9%"]},
    ...
  ],
  "columns": 3,
  "bubble_threshold": 50,
  "bar_color": "#0A466C",
  "y_label": "Index (2010 = 100)"
}
```

</details>

已知差异：

- Panel 1: threshold bubble badges/change labels retained as editable table columns, separate from native bars.
- Panel 2: threshold bubble badges/change labels retained as editable table columns, separate from native bars.
- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.

## c40_dot_distribution

C40 — Cleveland dot distribution plot (State of the Consumer 2026, Ex8).

![c40_dot_distribution 示例](examples/output/c40_dot_distribution.png)

数据：[完整示例](examples/c40.json) · [JSON spec](chartlib/specs/c40_dot_distribution.json) · [独立实现](charts/c40_dot_distribution.py)

Excel：**native/chart**。HTML：**native**。PNG/SVG 沿用该图的 Matplotlib 布局。

```python
from chartlib import render
render("c40", "examples/c40.json", path="out/c40.xlsx")
```

数据 schema（子字段的“必填”相对于父对象；数值单位不自动转换）：

| 路径 | 类型 | 必填 | 示例 |
|---|---|---|---|
| $ | object | 是 | 见样例 JSON |
| $._source | string | 否 | "Synthetic example created for v2 API validation; not transcribed report data." |
| $.series | array | 是 | 见样例 JSON |
| $.series[] | object | 是 | 见样例 JSON |
| $.series[].name | string | 是 | "Cohort A" |
| $.series[].color | string | 否 | "#0D2156" |
| $.rows | array | 是 | 见样例 JSON |
| $.rows[] | object | 是 | 见样例 JSON |
| $.rows[].label | string | 否 | "Synthetic behavior one" |
| $.rows[].group | string | 否 | "Group A" |
| $.rows[].values | object | 是 | 见样例 JSON |
| $.rows[].values.Cohort A | number / null | 否 | 30 |
| $.rows[].values.Cohort B | number / null | 否 | 45 |
| $.xmax | number | 否 | 100 |

参数表（统一入口放入 `style`；旧入口仍用同名关键字参数）：

| 参数 | 默认值 | 说明 |
|---|---|---|
| `theme` | `null` | 注册主题名称或主题 token 字典；各 renderer 使用其支持的 token |
| `figsize` | `null` | 静态图尺寸 [宽, 高]，单位英寸；Excel/HTML 使用自身布局 |
| `title` | `null` | 标题；Excel 绑定参数单元格 |
| `subtitle` | `null` | 副标题；特殊布局可能简化 |
| `source` | `null` | 来源注释 |
| `row_height` | `0.42` | 保留的独立 Matplotlib 参数；含义见原接口说明，其他 renderer 按能力支持 |

通用样式：`theme`、`font_family`、`dpi`、主题颜色 token。`figsize` 使用英寸，仅控制 PNG/SVG；Excel 与 HTML 按各自画布布局。图例、标注和坐标轴专属选项按上表及原接口说明提供，各格式细节可能不同。

<details><summary>原接口、字段含义与原图布局说明</summary>

```text
C40 — Cleveland dot distribution plot (State of the Consumer 2026, Ex8).

Rows = items (optionally grouped), each row carries several dots = series
(e.g. generations) on a shared 0-100 horizontal axis. An optional "overall"
reference can be drawn as a faint marker. Single-hue ramp distinguishes series.

Data schema:
{
  "rows": [
    {"label": "I go to secondhand shops", "group": "Replacing with alternatives",
     "values": {"Gen Z": 55, "Millennial": 53, "Gen X": 47, "Boomer": 40}}, ...
  ],
  "series": [{"name": "Gen Z", "color": "#0D2156"},
             {"name": "Millennial", "color": "#1E58A8"},
             {"name": "Gen X", "color": "#00B7F1"},
             {"name": "Boomer", "color": "#9CDCF9"}],
  "xmax": 100
}
```

</details>

已知差异：

- Client acceptance is input- and application-specific: verify named-range expansion, recalculation, fonts and layout in your Excel/WPS version. Recorded Excel checks and unverified WPS behavior are in validation/REPORT.md
- OOXML validation alone is not a client compatibility result.
