# 图表目录 Catalog

缩略图链接到 `examples/output/` 中的示例输出（PNG，另有同名 SVG）。
所有图表：`render(data, theme=None, **overrides) -> matplotlib.figure.Figure`。
数据输入统一支持 dict / JSON字符串 / .json文件路径；DataFrame 经
`charts._common.df_to_records()` 转换。

---

## C01 区域增长组合图 `c01_regional_growth_combo`
[![c01](examples/output/c01_regional_growth_combo.png)](examples/output/c01_regional_growth_combo.png)

- **适用**：多区域双口径（如美元/本币）增长率对比 + 预期CAGR + 资产明细表。
- **Schema**：`regions[]: {name, usd, local, cagr_usd, cagr_local}`；
  可选 `tables[]: {region, rows[]: {asset, y2024, y2025, y2030, growth, cagr}}`、`table_years[]`。
- **参数**：`show_tables=True`、`bar_width=0.32`、`value_decimals=1`、`table_columns=2`、`figsize`、`title/subtitle/source`。
- **假设**：原图世界地图底纹以浅灰底带替代。

## C02 排名双年份条形图 `c02_ranked_dual_bar`
[![c02](examples/output/c02_ranked_dual_bar.png)](examples/output/c02_ranked_dual_bar.png)

- **适用**：Top-N 排名 + 当前/未来规模 + CAGR/增长额指标列。
- **Schema**：`rows[]: {rank, name, v_now, v_future, cagr, growth_text, group}`，
  `group ∈ {mature, growth}`；`now_label/future_label/size_header/cagr_header/growth_header`。
- **参数**：`row_height=0.42`、`show_legend=True`、`figsize`。
- **健壮**：v_now 数值标签自动内置（白字）或外置，避免与 v_future 标签重叠。

## C03 双面板100%堆叠柱 `c03_stacked_pair`
[![c03](examples/output/c03_stacked_pair.png)](examples/output/c03_stacked_pair.png)

- **适用**：两个（或多个）主体的构成占比跨年对比，虚线显示结构迁移。
- **Schema**：`panels[]: {title, years[2], totals[2], segments[]: {label, values[2]}, highlight}`；
  `highlight="max"|索引|null`；`unit_header`。segments 按自下而上排列。
- **参数**：`col_width=0.55`、`figsize`。
- **健壮**：自动归一化到100%；<5%小段标签外置。

## C04 深色区间条形表 `c04_dark_range_table`
[![c04](examples/output/c04_dark_range_table.png)](examples/output/c04_dark_range_table.png)

- **适用**：深色主题市场/渠道对比表，规模区间条 + 多文本列。
- **Schema**：`rows[]: {market, aum_min, aum_max, aum_text?, cagr, firms, definition}`；`headers{}`。
- **参数**：`row_height=0.52`、`definition_width=34`、`figsize`；默认主题 `bcg_dark`。
- **说明**：条长∝上限（共同起点），亮绿段标出 min–max 区间。

## C05 增长贡献瀑布图 `c05_waterfall_cagr`
[![c05](examples/output/c05_waterfall_cagr.png)](examples/output/c05_waterfall_cagr.png)

- **适用**：增量逐项累加到总计（增长贡献分解），底部附CAGR行。
- **Schema**：`items[]: {label, value, cagr}`；`total`（缺省=求和）、`total_label`、`total_cagr`、`cagr_header`、`value_decimals=2`。
- **参数**：`bar_width=0.62`、`figsize`。
- **健壮**：负贡献下行绘制（灰底深边）；首项亮绿、总计深绿。

## C06 气泡机会矩阵 `c06_bubble_matrix`
[![c06](examples/output/c06_bubble_matrix.png)](examples/output/c06_bubble_matrix.png)

- **适用**：两维定性定位（成熟度×增速）+ 规模气泡（log面积）。
- **Schema**：`points[]: {label, x(0-100), y(0-100), size>0}`；
  `x_bands/y_bands[3]`、`x_bounds/y_bounds[2]`、`x_title/y_title/size_legend`。
- **参数**：`bands=True`（False=连续坐标轴模式）、`size_scale=1.0`、`label_size`、`figsize=(9.5,6.2)`。
- **健壮**：气泡面积按原图几何标定（area≈357·log10(size)+618 pt²）；标签自动避让。

## C07 路线图矩阵 `c07_roadmap_matrix`
[![c07](examples/output/c07_roadmap_matrix.png)](examples/output/c07_roadmap_matrix.png)

- **适用**：阶段×能力域建设路线图（箭头表头泳道矩阵）。
- **Schema**：`stages[]`（列标题），`rows[]: {capability, cells[][]}`（每格要点列表）。
- **参数**：`wrap_width=30`、`figsize`。行高按内容自适应。

## C08 圆点矩阵表 `c08_dot_matrix`
[![c08](examples/output/c08_dot_matrix.png)](examples/output/c08_dot_matrix.png)

- **适用**：多主体×多指标，百分比用圆点直径线性编码，附纯文本指标行。
- **Schema**：`columns[]: {label, color?}`；`rows[]: {metric, mode: "dot"|"text", suffix, values[]}`。
- **参数**：`figsize`。默认列色按原图顺序：墨绿/深绿/亮绿/荧光绿/淡绿/中灰/浅灰。
- **健壮**：小圆点（<14pt）数值自动移到点下方。

## C9 KPI卡片信息图 `c09_kpi_cards`
[![c09](examples/output/c09_kpi_cards.png)](examples/output/c09_kpi_cards.png)

- **适用**：KPI大数字 + 多维价值/能力卡片 + 总结横幅。
- **Schema**：`kpis[]: {value, label, note}`；`cards[]: {title, body, tag}`；`banner`；`card_columns=3`。
- **参数**：`body_width=40`、`figsize`。卡片行数自适应。

## C10 价值链热力矩阵 `c10_value_chain_heatmap`
[![c10](examples/output/c10_value_chain_heatmap.png)](examples/output/c10_value_chain_heatmap.png)

- **适用**：流程环节×渗透等级矩阵（如AI渗透度），列头附百分比区间。
- **Schema**：`stages[]: {name, unlock, cells: {primarily_ai, ai_augmented, top_opportunity, human_led}}`；
  `tier_labels{}`、`unlock_label`。空格渲染为空白。
- **参数**：`wrap_width=16`、`show_legend=True`、`figsize`。

---

## C11 KPI图标统计卡 `c11_kpi_icon_stats`
[![c11](examples/output/c11_kpi_icon_stats.png)](examples/output/c11_kpi_icon_stats.png)

- **适用**：影响力指标展示（大数字+图标圆+说明），如AI/自动化收益。
- **Schema**：`stats[]: {value, label, note, icon_color?, icon?}`；`columns=3`。
  icon ∈ {"clock","smile","cost", 任意单字符, null}（简化几何图标，假设项）。
- **参数**：`note_width=26`、`figsize`；默认主题 `bcg_retail`。
- **来源**：BCG 2026 Retail Predictions 板块01。

## C12 前后对比比例条 `c12_before_after_bars`
[![c12](examples/output/c12_before_after_bars.png)](examples/output/c12_before_after_bars.png)

- **适用**：两期数值对比（时长/成本缩短等），条长∝数值+方向箭头。
- **Schema**：`before/after: {label, value, unit}`；`direction: "down"|"up"|"auto"`；`caption`。
- **参数**：`before_color`（默认暖灰#DFD7CD）、`after_color`（默认浅绿#A8F0B8）、`figsize=(7.5,3.4)`。
- **来源**：Retail Predictions 板块02（48分钟→18分钟）。

## C13 单色竖条形图 `c13_cohort_bars`
[![c13](examples/output/c13_cohort_bars.png)](examples/output/c13_cohort_bars.png)

- **适用**：代际/分组单指标对比，数值标顶、双行类别标签。
- **Schema**：`items[]: {label, sublabel?, value}`；`color`（默认珊瑚#F48067）、`unit`、`legend?`。
- **参数**：`bar_width=0.55`、`figsize`。缺失值渲染为"–"。
- **来源**：Retail Predictions 板块03（9/16/18/27%）。

## C14 环形进度仪表 `c14_donut_gauges`
[![c14](examples/output/c14_donut_gauges.png)](examples/output/c14_donut_gauges.png)

- **适用**：1–N个百分比仪表（中心大数字+下方说明）。
- **Schema**：`gauges[]: {value(0-100), label, color?}`。
- **参数**：`inner_ratio=0.58`、`caption_width=26`、`figsize`。
  默认色循环：亮绿#21BF61→蓝#0977D7→珊瑚→紫→橙；底轨#E5E5E5。
- **来源**：Retail Predictions 板块04（77%绿/64%蓝）。

## C15 Top1高亮排名横条 `c15_highlight_ranked_bars`
[![c15](examples/output/c15_highlight_ranked_bars.png)](examples/output/c15_highlight_ranked_bars.png)

- **适用**：单系列排名，第一名强调色、其余暖灰（C02的轻量版）。
- **Schema**：`items[]: {label, value}`；`highlight: "max"|index|null`；`unit`；`sort=false`。
- **参数**：`row_height=0.42`、`figsize`。
- **来源**：Retail Predictions 板块05（79/72/71/69/67/63/59%）。

## C16 发散条形+伴随指标双面板 `c16_diverging_dual_panel`
[![c16](examples/output/c16_diverging_dual_panel.png)](examples/output/c16_diverging_dual_panel.png)

- **适用**：正负变化（左panel零轴发散）+ 同序伴随指标（右panel水平条），类别专属色贯穿。
- **Schema**：`categories[]: {label, color?, diverging_value, companion_value}`；
  `left_title/right_title`；`left_format="{:+.1f}%"`、`right_format="${:.1f}K"`。
- **参数**：`row_height=0.42`、`figsize`。右panel底轨#E8DBD3，零轴#323232。
- **来源**：Retail Predictions 板块06（客流−4.1%~+7.6% + HHI $74.9K~119.5K）。

---

## C17 AI采纳状态矩阵 `c17_adoption_matrix`
[![c17](examples/output/c17_adoption_matrix.png)](examples/output/c17_adoption_matrix.png)
- **适用**：价值链阶段×AI用例，双色状态（起步/已规模化）。来源：AI in CPG & Retail Ex1。
- **Schema**：`sections[]: {name, stages[]: {name, cases[]: {label, status}}}`；`status_labels/status_colors`。
- **参数**：`chip_width=22`、`figsize`；默认主题 `bcg_cgf`。状态为推断假设。

## C18 成熟度100%堆叠条 `c18_maturity_stacked_bars`
[![c18](examples/output/c18_maturity_stacked_bars.png)](examples/output/c18_maturity_stacked_bars.png)
- **适用**：多组成熟度分布对比。来源：AI in CPG & Retail Ex2（CPG 6/76/18 vs Retail 40/15/45）。
- **Schema**：`groups[]: {name, segments[]: {label, value, color?}}`；`segment_colors`。
- **参数**：`bar_height=0.5`、`figsize`。小段百分数自动外置。

## C19 分组区间条形图 `c19_grouped_range_bars`
[![c19](examples/output/c19_grouped_range_bars.png)](examples/output/c19_grouped_range_bars.png)
- **适用**：浅色分组min–max区间+总计行+文本行。来源：AI in CPG & Retail Ex3（bps）。
- **Schema**：`groups[]: {name, items[]: {label, min?, max?, text?}, total?}`；`unit`、`color`。
- **参数**：`row_height=0.4`、`figsize`。

## C20 Today→Future流程对比 `c20_today_future_flow`
[![c20](examples/output/c20_today_future_flow.png)](examples/output/c20_today_future_flow.png)
- **适用**：现状vs未来双栏编号步骤+中央箭头。来源：AI in CPG & Retail Ex6。
- **Schema**：`left/right: {title, steps[]: {title, body}}`；`left_label/right_label`。
- **参数**：`figsize=(11,5.2)`。文字通用化。

## C21 技术栈分层 `c21_tech_stack_layers`
[![c21](examples/output/c21_tech_stack_layers.png)](examples/output/c21_tech_stack_layers.png)
- **适用**：彩色层带架构+示例+右侧注释。来源：AI in CPG & Retail Ex7。
- **Schema**：`layers[]: {name, examples, note, color?}`。
- **参数**：`layer_height=0.9`、`figsize`。色循环 绿/teal/靛蓝/墨绿/沙。

## C22 预订中心宽表 `c22_booking_center_wide_table`
[![c22](examples/output/c22_booking_center_wide_table.png)](examples/output/c22_booking_center_wide_table.png)
- **适用**：排名+多年规模迷你slope+增长$B/%+CAGR+来源地区。来源：GWR2025 Ex2。
- **Schema**：`years[]`；`rows[]: {name, group, sizes{year:val}, growth_abs, growth_pct, cagr, top_source}`。
- **参数**：`row_height=0.46`、`figsize`。2019规模为估计。

## C23 资本流向地图 `c23_flow_map`
[![c23](examples/output/c23_flow_map.png)](examples/output/c23_flow_map.png)
- **适用**：定位气泡（CAGR+流入）+弧线流向+流量标签。来源：GWR2025 Ex3。
- **Schema**：`nodes[]: {label, x, y, cagr, inflow}`；`flows[]: {from, to, value}`；`sources[]`；`inflow_unit`。
- **参数**：`node_radius=4.2`、`figsize=(11.5,6.5)`。地图底纹简化（假设）。

## C24 增长分解堆叠柱 `c24_growth_decomposition`
[![c24](examples/output/c24_growth_decomposition.png)](examples/output/c24_growth_decomposition.png)
- **适用**：N根100%堆叠柱（4段绿渐层）+总增速+KPI圆标。来源：GWR2025 Ex4/Ex5。
- **Schema**：`segment_labels[]`；`columns[]: {name, total_growth, segments[4], kpi?: {size, cagr}}`。
- **参数**：`bar_width=0.5`、`figsize`。

## C25 驱动树+杠杆卡 `c25_driver_tree`
[![c25](examples/output/c25_driver_tree.png)](examples/output/c25_driver_tree.png)
- **适用**：左侧数值树+右侧模块杠杆清单（高亮）。来源：GWR2025 Ex6。
- **Schema**：`tree: {nodes[]: {id,label,value,x,y}, edges[]}`；`modules[]: {name, levers[]: {id,text,highlight}}`。
- **参数**：`figsize=(12.5,6.5)`。杠杆文字通用化。

## C26 预测堆叠柱+分裂CAGR圆 `c26_forecast_stacked_cagr`
[![c26](examples/output/c26_forecast_stacked_cagr.png)](examples/output/c26_forecast_stacked_cagr.png)
- **适用**：地区×多年堆叠柱（交易/非交易）+增速箭头+分裂半圆CAGR。来源：GPR2026 Ex1。
- **Schema**：`years[]/periods[]`；`regions[]: {name, txn[], non[], growth[], cagr[[upper,lower],...]}`（upper=非交易,lower=交易）。
- **参数**：`row_height=1.0`、`figsize`。部分2019拆分为估计。

## C27 TSR指数多线对标 `c27_tsr_index_lines`
[![c27](examples/output/c27_tsr_index_lines.png)](examples/output/c27_tsr_index_lines.png)
- **适用**：基期=100多系列折线+右侧年均TSR表。来源：GPR2026 Ex3。
- **Schema**：`base_label`；`periods[]`；`series[]: {name, color?, values[], annual_tsr}`。
- **参数**：`figsize=(12,6.2)`。中间年份指数为矢量反解估计；色-名映射按端点匹配。

## C28 战场统计矩阵 `c28_battleground_matrix`
[![c28](examples/output/c28_battleground_matrix.png)](examples/output/c28_battleground_matrix.png)
- **适用**：行=战场（大百分数）+为何重要+需证明双文本列。来源：GPR2026 Ex5（44%/79%/73%）。
- **Schema**：`columns[]`；`rows[]: {name, stat, why, prove}`。
- **参数**：`figsize=(12,5.0)`。文字通用化。

---

## C29 发散情绪条+净占比块 `c29_diverging_sentiment_bars`
[![c29](examples/output/c29_diverging_sentiment_bars.png)](examples/output/c29_diverging_sentiment_bars.png)
- **适用**：双向情绪对比+右侧净占比/变化大色块。来源：Consumer Radar p2/p3。
- **Schema**：`rows[]: {label, group, left, right}`；`left_label/right_label/left_color/right_color`；`summary[]: {label, value, color}`。
- **参数**：`row_height=0.42`、`figsize`；默认主题 `bcg_consumer`。

## C30 多期分组柱+汇总块 `c30_grouped_period_bars`
[![c30](examples/output/c30_grouped_period_bars.png)](examples/output/c30_grouped_period_bars.png)
- **适用**：多时点分组竖条+高亮框+增幅徽章+底部汇总块。来源：Consumer Radar p4/p7、AI Value Gap p6。
- **Schema**：`periods[]/period_colors[]`；`items[]: {label, values[], highlight?, growth?}`；`summary[]?`。
- **参数**：`bar_width=0.30`、`figsize`。

## C31 品类二值热力矩阵 `c31_category_heatmap`
[![c31](examples/output/c31_category_heatmap.png)](examples/output/c31_category_heatmap.png)
- **适用**：行=品类、列=市场（分组）的二值矩阵（净增加/减少）。来源：Consumer Radar p5。
- **Schema**：`row_labels[]`；`cols[]: {label, group}`；`matrix[][]: 1|0`；`increase_color/decrease_color/increase_label/decrease_label`。
- **参数**：`cell_pad=0.06`、`figsize`。示例矩阵从矢量精确反解。

## C32 环形仪表网格 `c32_donut_matrix`
[![c32](examples/output/c32_donut_matrix.png)](examples/output/c32_donut_matrix.png)
- **适用**：行=阶段、列=品类的环形网格+行动箭头。来源：Consumer Radar p8。
- **Schema**：`row_labels[]/col_labels[]`；`values[][]`；`color/track/action_labels`。
- **参数**：`figsize`。环形用椭圆变换保持正圆。

## C33 价值倍数条 `c33_value_multiples`
[![c33](examples/output/c33_value_multiples.png)](examples/output/c33_value_multiples.png)
- **适用**：未来就绪型相对落后者的倍数（Nx）水平条。来源：AI Value Gap Ex1右panel。
- **Schema**：`items[]: {label, multiple}`；`unit/color/baseline_label`。
- **参数**：`row_height=0.5`、`figsize`。

## C34 核心/支持价值分解 `c34_value_decomposition`
[![c34](examples/output/c34_value_decomposition.png)](examples/output/c34_value_decomposition.png)
- **适用**：100%水平分解（核心绿/支持棕褐）+总计徽章+变化pp徽章。来源：AI Value Gap Ex3。
- **Schema**：`groups[]: {name, total, color, segments[]: {label, value}}`；`changes[]: {label, delta}`。
- **参数**：`figsize=(12,5.6)`。

## C35 工作流影响表 `c35_workflow_impact_table`
[![c35](examples/output/c35_workflow_impact_table.png)](examples/output/c35_workflow_impact_table.png)
- **适用**：行业带+工作流+AI类型迷你饼+采纳进度条+影响哑铃+KPI。来源：AI Value Gap Ex4。
- **Schema**：`rows[]: {industry, workflow, ai_type:{predictive,genai}, adoption, impact_current, impact_expected, kpi}`；`industry_colors`。
- **参数**：`row_height=0.7`、`figsize`。AI类型拆分为估计。

## C36 采纳阶段分布面积对比 `c36_stage_distribution`
[![c36](examples/output/c36_stage_distribution.png)](examples/output/c36_stage_distribution.png)
- **适用**：采纳阶段分布面积/折线双系列+部署总计+月数注释。来源：AI Value Gap Ex8。
- **Schema**：`stages[]`；`series[]: {name, values[], color, deployed_total?}`；`annotation?`。
- **参数**：`figsize=(11,5.4)`。

## C37 冰山模型+挑战条 `c37_iceberg_challenges`
[![c37](examples/output/c37_iceberg_challenges.png)](examples/output/c37_iceberg_challenges.png)
- **适用**：冰山（水上算法/技术，水下人员组织流程）+挑战排名双色横条。来源：AI Value Gap Ex10。
- **Schema**：`iceberg[]: {label, pct, zone}`；`challenges[]: {label, value, highlight?}`。
- **参数**：`figsize=(12.5,6.2)`。

---

## 公共参数（所有图表）

| 参数 | 说明 |
|---|---|
| `theme` | `"bcg_green"`（默认）/ `"bcg_dark"` / `"bcg_retail"`（C11–C16）/ `"bcg_cgf"`（C17–C21）/ `"bcg_payments"`（C26–C28）/ `"bcg_consumer"`（C29–C37）/ 自定义dict |
| `**theme_overrides` | 任意主题键覆盖：`green_dark`、`green_bright`、`font_title`、`dpi` 等（见 themes/bcg_green.py） |
| `title` / `subtitle` | 标题 / 小标（如 "Exhibit 1"） |
| `source` | 底部来源注释 |
| `figsize` | (宽, 高) 英寸；缺省按数据量自适应 |

输出：`charts._common.save(fig, "路径/名", formats=("png","svg"))`。