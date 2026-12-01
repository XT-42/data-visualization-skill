# v2.0.0 多格式验证报告

日期：2026-12-01。全部 40 张图基于原仓库增量实现。结果指明具体检查范围；`PASS` 不是逐像素视觉一致或 WPS 认证。

## 已执行检查

| 检查 | 结果 | 证据/范围 |
|---|---|---|
| 快速行为与回归测试 | 102 passed，62 subtests passed | 核心事实、输入、公式、Excel/HTML、旧图修正、API、CLI及审查回归 |
| 旧接口渲染 | 160 次通过 | 40 张 × 原样例及 3 组随机数据；强制 canvas draw 并保存 PNG |
| 原样例多格式 | 160 PASS | 40 张 × XLSX/PNG/SVG/HTML；逐文件检查结构、引用、文字及离线脚本 |
| 边界多格式 | 960 PASS + 320 EXPECTED_REJECTION，0 FAIL | 40 张 × 8 类输入 × 4 格式 |
| 真实 Excel 客户端 | 40 PASS | Excel 16.0；独立隐藏实例打开、全重算、图表及系列数量与 OOXML 比较；关闭不保存 |
| 实际修改/追加 | 通过代表性用例 | c13 从 [5] 变 [17,23]；不是每图追加/删除行为的全量客户端测试 |
| 负向瀑布 | 通过代表性用例 | Excel 实际系列保留负贡献及负总计 [-5,-5,-10]，辅助基线正确 |
| 旧签名比对 | 40/40 一致 | 对照审计时记录，见 legacy_signatures.json |
| 安装 | 本地 editable 构建/安装成功 | Python 3.11；核心及可选运行库实际可用；不是全新系统的离线依赖安装证明 |
| Skill | 格式检查通过 | skill-creator quick_validate，UTF-8 模式 |

## 支持等级

Excel：10 张 `native`，30 张 `approximated`。native 图为 c02, c03, c06, c12, c13, c14, c15, c18, c39, c40。30 张近似保留原生图表/辅助列或可编辑链接单元格，无必须以纯图片交付的图。HTML：11 张 native、29 张 approximated；PNG/SVG 延续原 Matplotlib 实现。具体信息布局/混合视图见 catalog。

## 边界数据与复测记录

每图包含固定种子随机数据、单行/单组、可空指标缺失、128 行/面板、极端指标、超长中文标签、空对象、无穷数。空对象和无穷数为不合法输入，四种格式均明确拒绝，共 320 次预期拒绝。有效边界输入共 960 次输出通过。大数据会展开为更多事实行；本轮测试 capacity=2048 足以容纳最大 1152 行的样本，生产默认容量为 10000。

首轮曾出现坐标/控制字段 schema 错误、固定多面板间距问题、测试容量不足、缺失值处理问题。修复后只针对受影响图和用例重跑，按 (图表,用例,格式) 替换对应记录，不重复累计成功次数。极端值测试仅放大指标，保留坐标/排版控制参数，避免把布局参数当指标。最终 CSV 为修复后结果。

## 独立发布审查

独立审查复现并修复 3 项问题：C29 负数左侧 Excel 公式与 shared facts 方向相反；刷新时多视图标题被首个标题覆盖；C26 缺省 CAGR 时增长率未进入事实表。新增 3 个用户行为回归，实际复跑通过。既有标题测试同步改为检查刷新文件中的实际标题和数值。

## 已知差异与未验证事项

- Excel 信息图使用链接单元格布局，新增展示行/板块要重新生成。原生图表通过连续键行的动态名称扩展，容量有限；初始 Table 区域不会代替命名区域自动扩大。结构变化不能依靠 refresh 自动反推。
- 地图轮廓、弧线流向、树连接、特殊标注、布局及色彩细节会简化。c38 的 Excel 柱宽使用等宽近似；HTML 保留宽度语义。c32 超过 100 个环形格时使用可编辑热力表，并输出 warning。
- 修改颜色/字体参数需刷新；图表标题直接引用参数单元格。SVG 文字可编辑，需要目标字体；默认 DPI、字体替代及客户端排版可能不同。
- WPS/LibreOffice 在本次环境中不可用，未做 WPS 实际打开、动态名称兼容或 LibreOffice 转图验收。
- 本地 HTML 浏览器预览被访问限制阻断，未验证实际点击/缩放。已验证内嵌脚本、无外部 script src、真实 Plotly 数据或可搜索表格、转义及交互脚本行为；没有把静态截图包装成交互图。
- 人工视觉抽查了 c05/c07/c24 的静态示例；未声称 160 个输出均通过人工视觉比较。Excel 客户端打开/重算与系列保留不代表每张图的视觉质量或追加/删除全覆盖。
- 102 项测试和公式事实一致性断言覆盖共享变换与输出契约，不能替代每个自定义 Matplotlib 几何的数值视觉识别。保留部分旧布局硬编码及重复代码，以控制增量迁移风险。
- 原样例来源保留；c38–c40 为合成示例。单位不自动推断；格式化展示文本不能直接代替数值指标。

## 可复现材料

- [原样例矩阵](consistency_matrix.csv)；[边界矩阵](boundary_matrix.csv)；[汇总 JSON](run_summary.json)。
- [Excel 客户端记录](excel_client_results.json)；[修改/追加实测](excel_edit_probe.json)；[负向瀑布实测](excel_negative_probe.json)；[旧签名](legacy_signatures.json)。
- `python -m pytest --ignore=tests/test_all.py -q`；`python tests/test_all.py`。
- `python scripts/validate_formats.py --out tests/artifacts/formats`；`python scripts/validate_boundaries.py --out tests/artifacts/boundaries`。
- Windows、已安装 Excel 和可选 pywin32 时，运行 `python scripts/check_excel_client.py <生成目录> <结果.json>`。

## 图表 × 格式对比

| 图表 | Excel | PNG | SVG | HTML |
|---|---|---|---|---|
| c01_regional_growth_combo | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c02_ranked_dual_bar | PASS · native | PASS · native | PASS · native | PASS · approximated |
| c03_stacked_pair | PASS · native | PASS · native | PASS · native | PASS · approximated |
| c04_dark_range_table | PASS · approximated | PASS · native | PASS · native | PASS · native |
| c05_waterfall_cagr | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c06_bubble_matrix | PASS · native | PASS · native | PASS · native | PASS · approximated |
| c07_roadmap_matrix | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c08_dot_matrix | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c09_kpi_cards | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c10_value_chain_heatmap | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c11_kpi_icon_stats | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c12_before_after_bars | PASS · native | PASS · native | PASS · native | PASS · native |
| c13_cohort_bars | PASS · native | PASS · native | PASS · native | PASS · native |
| c14_donut_gauges | PASS · native | PASS · native | PASS · native | PASS · native |
| c15_highlight_ranked_bars | PASS · native | PASS · native | PASS · native | PASS · native |
| c16_diverging_dual_panel | PASS · approximated | PASS · native | PASS · native | PASS · native |
| c17_adoption_matrix | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c18_maturity_stacked_bars | PASS · native | PASS · native | PASS · native | PASS · native |
| c19_grouped_range_bars | PASS · approximated | PASS · native | PASS · native | PASS · native |
| c20_today_future_flow | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c21_tech_stack_layers | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c22_booking_center_wide_table | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c23_flow_map | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c24_growth_decomposition | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c25_driver_tree | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c26_forecast_stacked_cagr | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c27_tsr_index_lines | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c28_battleground_matrix | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c29_diverging_sentiment_bars | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c30_grouped_period_bars | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c31_category_heatmap | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c32_donut_matrix | PASS · approximated | PASS · native | PASS · native | PASS · native |
| c33_value_multiples | PASS · approximated | PASS · native | PASS · native | PASS · native |
| c34_value_decomposition | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c35_workflow_impact_table | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c36_stage_distribution | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c37_iceberg_challenges | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c38_marimekko | PASS · approximated | PASS · native | PASS · native | PASS · approximated |
| c39_small_multiples | PASS · native | PASS · native | PASS · native | PASS · approximated |
| c40_dot_distribution | PASS · native | PASS · native | PASS · native | PASS · native |
