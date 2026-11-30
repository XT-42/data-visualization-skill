---
name: chart-library
description: BCG-style parameterized chart library (37 chart types extracted from BCG Global Wealth Reports 2025/2026, 2026 Retail Predictions, AI in CPG & Retail (CGF x BCG), Global Payments Report 2026, Global Consumer Radar, and The Widening AI Value Gap / Build for the Future 2025). Use when the user asks for consulting-style / BCG-style charts, growth contribution waterfalls, ranked dual-year bars, 100% stacked composition comparisons, bubble opportunity matrices, dot-size matrix tables, roadmap matrices, KPI card infographics, value-chain heatmaps, dark range-bar tables, KPI icon stat cards, before/after comparison bars, cohort bar charts, donut progress gauges, top-highlight ranked bars, diverging bars with a companion metric panel, AI adoption matrices, maturity stacked bars, grouped range bars, today-future process flows, tech-stack layers, booking-center wide tables with rank trajectories, capital flow maps, growth decomposition bars, driver trees, revenue forecast stacked columns with split CAGR gauges, indexed multi-line TSR benchmarks, battleground stat matrices, diverging sentiment bars with net blocks, multi-period grouped bars, binary category heatmaps, donut gauge matrices, value multiples bars, core/support value decomposition, workflow impact tables, adoption-stage distribution areas, or iceberg models with challenge bars. Renders PNG/SVG from DataFrame/CSV/JSON data via Python + matplotlib.
version: 1.3.0
---

# chart-library — BCG 风格参数化图表库

37 种图表模板，视觉规范（配色/布局/标注）从 BCG《Global Wealth Report 2025/2026》、
《2026 Retail Predictions》、《AI in CPG & Retail》(CGF×BCG)、《Global Payments
Report 2026》、《Global Consumer Radar》与《The Widening AI Value Gap / Build for
the Future 2025》PDF 矢量数据中精确提取。数据与样式完全解耦：传入任意新数据即可出图。

## 使用流程（agent 按此执行）

1. **理解需求**：从用户的数据与意图出发，按下方「图表选择指南」选定 chart_id。
   用户未明确图型时，根据数据形态推荐并简述理由。
2. **准备数据**：把用户数据（DataFrame/CSV/JSON）整理成该图 schema（见
   `catalog.md` 或各模块 docstring）。DataFrame 用
   `charts._common.df_to_records(df)` 转 records 后装入对应字段。
3. **渲染**：
   ```python
   import sys; sys.path.insert(0, "<skill根目录>")
   from charts import render_chart
   from charts._common import save
   fig = render_chart("c05_waterfall_cagr", data,
                      title="标题", subtitle="Exhibit X",
                      source="Source: ...")
   save(fig, "输出路径/图名", formats=("png", "svg"))
   ```
4. **样式覆盖**（可选）：`theme="bcg_dark"` 或任意主题键覆盖，如
   `render_chart(..., green_dark="#005577", font_title=18)`；
   每个模块还有 `figsize`、`show_tables`、`bands` 等专属参数（见 catalog.md）。
5. **验证**：输出后检查文字是否重叠/裁剪；数据量极端时调整 `figsize`。

## 图表选择指南

| 用户意图 / 数据形态 | chart_id | 说明 |
|---|---|---|
| 增长贡献分解、逐项累加到总计（瀑布图） | `c05_waterfall_cagr` | 支持负贡献、底部CAGR行 |
| 排名对比 + 当前/未来两个规模值 | `c02_ranked_dual_bar` | 叠加条+排名徽章+指标列 |
| 构成占比跨年对比（100%堆叠+连线） | `c03_stacked_pair` | 多面板、虚线连接同组段 |
| 多区域双口径增长 + 明细表（组合图） | `c01_regional_growth_combo` | 分组条形+CAGR圆点+表格组 |
| 机会矩阵：两维定位 + 规模气泡 | `c06_bubble_matrix` | 3×3定性分带，log气泡 |
| 多主体×多指标，百分比用圆点大小编码 | `c08_dot_matrix` | 直径线性编码+文本行 |
| 阶段×能力路线图 / 泳道矩阵 | `c07_roadmap_matrix` | 箭头表头+要点单元格 |
| KPI大数字 + 多维价值卡片信息图 | `c09_kpi_cards` | KPI行+卡片网格+总结横幅 |
| 价值链/流程环节 × 等级热力矩阵 | `c10_value_chain_heatmap` | 4级色阶+机会标记+百分比列头 |
| 深色主题市场对比表（区间条） | `c04_dark_range_table` | AUM区间条+文本列 |
| 大数字+图标圆统计卡（影响指标） | `c11_kpi_icon_stats` | 图标圆+大数字+说明，可横排/网格 |
| 前后两期对比（时长/成本缩短） | `c12_before_after_bars` | 比例条+方向箭头 |
| 分组/代际单色竖条形对比 | `c13_cohort_bars` | 数值标顶+双行标签 |
| 百分比环形进度仪表（1–N个） | `c14_donut_gauges` | 中心大百分数+说明 |
| 单系列排名横条（Top1高亮） | `c15_highlight_ranked_bars` | 轻量版，无徽章/指标列 |
| 正负发散条形+伴随指标双面板 | `c16_diverging_dual_panel` | 类别专属色贯穿两panel |
| 价值链×用例采纳状态矩阵 | `c17_adoption_matrix` | 双色状态芯片（起步/已规模化） |
| 成熟度分布100%堆叠条（多组） | `c18_maturity_stacked_bars` | 水平堆叠+段内百分数 |
| 分组区间条形图（浅色+总计） | `c19_grouped_range_bars` | min–max区间+总计行+文本行 |
| Today→Future流程对比 | `c20_today_future_flow` | 双栏编号步骤+中央箭头 |
| 技术栈分层架构 | `c21_tech_stack_layers` | 彩色层带+示例+右侧注释 |
| 排名+多年轨迹+多指标宽表 | `c22_booking_center_wide_table` | 迷你slope+增长/CAGR/来源列 |
| 地理资本流向图 | `c23_flow_map` | 定位气泡+弧线流向+流量标签 |
| 增长分解堆叠柱+KPI圆标 | `c24_growth_decomposition` | 4段绿渐层+顶部规模圆 |
| 驱动树+杠杆卡（高亮） | `c25_driver_tree` | 数值树+模块杠杆清单 |
| 收入预测堆叠柱+分裂CAGR圆 | `c26_forecast_stacked_cagr` | 多年堆叠+增速箭头+半圆CAGR |
| 指数化多线财务对标 | `c27_tsr_index_lines` | 基期=100多线+右侧年均TSR表 |
| 大百分数+双文本列战场矩阵 | `c28_battleground_matrix` | 行带+统计数+为何/需证明 |
| 发散情绪条+净占比/变化块 | `c29_diverging_sentiment_bars` | 中心轴双向条+右侧大色块 |
| 多期分组柱+高亮框+汇总块 | `c30_grouped_period_bars` | 绿阶时点+增幅徽章 |
| 品类二值热力矩阵 | `c31_category_heatmap` | 净增加/减少双色+分组括号 |
| 环形仪表网格（行×列） | `c32_donut_matrix` | 每格环形+中心数+行动箭头 |
| 价值倍数条（Nx） | `c33_value_multiples` | 水平倍数条 |
| 核心/支持价值分解 | `c34_value_decomposition` | 100%分解+总计/变化pp徽章 |
| 工作流影响表 | `c35_workflow_impact_table` | 行业带+迷你饼+采纳条+影响哑铃 |
| 采纳阶段分布面积对比 | `c36_stage_distribution` | 双系列面积+部署总计 |
| 冰山模型+挑战排名条 | `c37_iceberg_challenges` | 水上/水下分区+双色横条 |

短别名可用：`c01`…`c37`。

## 主题

- `bcg_green`（默认，财富报告精确配色）
- `bcg_dark`（深色面板）
- `bcg_retail`（零售信息图扩展色：珊瑚/蓝/紫/黄/暖灰；C11–C16 默认）
- `bcg_cgf`（AI in CPG & Retail：薄荷/teal/靛蓝/墨绿；C17–C21 默认）
- `bcg_payments`（全球支付报告：荧光绿+多系列色；C26–C28 默认）
- `bcg_consumer`（消费雷达/AI价值差距：珊瑚/红/棕褐/绿；C29–C37 默认）

## 数据与健壮性约定

- 所有数值字段容忍 `None`/`NaN`（跳过或显示 "–"）。
- 坐标范围自适应数据；负值有专门处理（C01 负条形、C05 下行瀑布）。
- 标签防重叠：C06 气泡标签自动避让，C02 数值智能内/外置，C03 小段外标。
- 中文字体回退 Microsoft YaHei；英文用 Arial（原PDF专有字体的替代假设）。

## 目录

- `charts/` 37个模块 + `_common.py`（load_data/save/主题工具）
- `themes/` `bcg_green`（默认）/ `bcg_dark` / `bcg_retail` / `bcg_cgf` / `bcg_payments` / `bcg_consumer`
- `examples/` c01–c37 示例数据(JSON) + `output/` 示例输出(PNG/SVG)
- `catalog.md` 每图缩略图、schema、参数表
- `tests/` `python tests/test_all.py`（原数据+3组随机数据×37图）
- `scripts/render_examples.py` 一键重渲染全部示例

## 版权说明

仅复刻图表形式与视觉风格。示例数值来自公开报告并标注来源；
战略框架类文字（C07/C09/C10/C04定义列、C20/C21/C25/C28描述）已通用化改写，
使用时请填入自己的内容。C17采纳状态、C22/C26部分拆分值、C27中间年份指数、
C35的AI类型拆分为推断/矢量反解估计，已在对应 examples JSON 中标注假设；
C31二值矩阵从矢量填色精确反解（无假设）。