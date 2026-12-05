---
name: chart-dna-viz
description: Professional data-visualization chart asset library built on the Chart DNA Protocol V1.0. 42 consulting-style (BCG/McKinsey) chart templates, each with a 12-layer chart-dna.json, parameterized data contract, and three render targets (editable Excel XLSX, offline interactive HTML/SVG, high-density PNG). Use when the user asks to create consulting-style charts, extract chart DNA from PDF/HTML references, migrate chart designs into reusable templates, or render a chart into Excel/HTML/PNG from new data. Supports automatic chart selection by data shape and analysis intent.
version: 1.0.0
---

# chart-dna-viz — Chart DNA 专业图表资产库

按《Chart DNA 协议 V1.0》构建。每个图表 = 12层 DNA 配置 + 数据契约 + 三格式渲染器。
数据 / 样式 / 计算逻辑 / 渲染代码完全解耦；换任意符合契约的新数据即可重新生成。

## 触发条件
- 用户要做咨询风格（BCG/麦肯锡/贝恩/FT/Economist）数据图表。
- 用户要从 PDF/HTML 参考提取图表 DNA、迁移图表设计为可复用模板。
- 用户要把图表输出为 Excel（可编辑）/ HTML（交互）/ PNG（高清）。
- 用户给出数据集，需要自动匹配合适图表。

## 任务流程（agent 按此执行）
1. **识别数据**：字段、类型、粒度、分布、业务含义。
2. **判断分析问题**：比较/趋势/分布/构成/相关性/排名/贡献度/变化归因/流向/层级。
3. **过滤+匹配**：读 `chart-catalog.json`，按 `data_contract` 过滤不兼容图表，再按分析目的匹配。
   优先分析适用性与数据表达准确性，而非复杂度/美观。
4. **选主题**：`style-registry.json`（bcg_green/bcg_dark/bcg_retail/bcg_cgf/bcg_payments/bcg_consumer/mckinsey）。
5. **检查输出格式支持**：读该图 `render_targets.{xlsx,html,png}.support`（native/partial/unsupported）。
6. **绑定数据+渲染**：
   ```python
   import sys, json; sys.path.insert(0, "<root>/renderers")
   import engine
   dna = json.load(open("<root>/charts/<chart_id>/chart-dna.json", encoding="utf-8"))
   data = json.load(open("my_data.json", encoding="utf-8"))   # 须符合 data_contract
   engine.render_all("<chart_id>", data, dna, "out/")          # 生成 png/html/xlsx
   ```
7. **质量检查**：数值/视觉/文件完整性；Excel 可编辑性不得虚假声明。
8. **输出+限制说明**：unsupported 格式如实告知，不伪造文件。

## 按需加载（避免一次读全库）
- 选图：只读 `chart-catalog.json`。
- 取某图规范：只读 `charts/<id>/chart-dna.json`。
- 取色板：只读 `style-registry.json`。
- 渲染：`renderers/engine.py`（PNG 复用 `renderers/png_legacy/charts/`）。
- 校验：`chart-dna.schema.json` + `scripts/validate.py`。

## 图表选择指南（family → chart_id）
- 贡献度/分解：c05_waterfall_cagr, c24_growth_decomposition, c34_value_decomposition, c42_posneg_stacked_contribution
- 排名：c02_ranked_dual_bar, c15_highlight_ranked_bars, c22_booking_center_wide_table
- 构成：c03_stacked_pair, c14_donut_gauges, c18_maturity_stacked_bars, c32_donut_matrix, c38_marimekko
- 趋势：c27_tsr_index_lines, c30_grouped_period_bars, c36_stage_distribution
- 分布：c06_bubble_matrix, c40_dot_distribution
- 矩阵/热力：c10_value_chain_heatmap, c17_adoption_matrix, c31_category_heatmap, c41_data_bar_table
- 比较：c13_cohort_bars, c29_diverging_sentiment_bars, c33_value_multiples, c39_small_multiples
- 信息图：c07_roadmap_matrix, c09_kpi_cards, c11_kpi_icon_stats, c20_today_future_flow, c21_tech_stack_layers, c25_driver_tree, c28_battleground_matrix, c37_iceberg_challenges
- 流向/地理：c23_flow_map
- 变化：c12_before_after_bars, c16_diverging_dual_panel

## 三格式支持约定
- **PNG**：全部 native（matplotlib，2x 密度，透明背景可选）。
- **HTML**：全部 native（离线 SVG + 内嵌数据 JSON + 悬停提示，响应式 viewBox）。
- **XLSX**：bar/line/pie/area/scatter 类 native（原生图表绑定数据表，改数据即更新）；
  表格/热力类 partial（条件格式数据条/色阶）；信息图类 unsupported（仅数据表，如实标注）。

## 质量与诚实约束
- 参数溯源：observed/derived/estimated(带_basis)/proposed/null。
- 禁止捏造精确字体/颜色/数据/业务结论；结论须由新数据计算生成。
- 无法执行的测试标 untested，不得伪造通过。
- 比例真实，不得为视觉扭曲数据。

## 目录
- `chart-catalog.json` 图表索引 · `chart-dna.schema.json` DNA规范 · `style-registry.json` 色板
- `charts/<id>/` chart-dna.json + data.json
- `renderers/` engine.py + png_legacy/（PNG后端）
- `scripts/` build_dna / generate_samples / validate
- `adapters/` 各平台适配 · `tests/` 质量回归 · `assets/samples/` 三格式样例
- `references/采集清单.md` · `CHANGELOG.md` · `README.md`