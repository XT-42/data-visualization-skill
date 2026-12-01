---
name: chart-library-skill
description: >-
  Create editable Excel charts, report figures and offline interactive HTML from table data using 40 consulting chart templates. Use for Excel charts or editable charts, PNG/SVG figures for PPT and reports, and interactive chart pages; recommend chart types from the data shape and default to Excel when no format is specified.
metadata:
  version: 2.0.0
---

# Chart library

本库在原有 40 个图表模块上提供多格式入口，优先级为 **Excel > PNG > SVG > HTML**。先识别用户意图与数据结构，再读取 [catalog.md](catalog.md) 中对应图的 schema、参数、截图及支持等级。

## 输出选择

| 用户表达/用途 | 默认输出 | 操作 |
|---|---|---|
| “做个 Excel 图表”“给我可编辑的图” | XLSX | 优先原生图表；信息图使用可编辑单元格近似，并说明等级 |
| 给表格要求出图，未指定格式 | XLSX | 根据数据形态推荐合适图，使用默认 Excel；只有影响口径/映射的信息缺失时才询问 |
| PPT、报告、印刷或静态插图 | PNG；需要矢量时 SVG | PNG 设置 dpi；SVG 保留文字节点，检查字体与裁剪 |
| 交互、网页、悬停或缩放 | HTML | 输出单文件离线 HTML，数值图使用 Plotly；信息图使用可搜索表格 |
| 已明确指定格式 | 该格式 | 尊重指定格式，说明已知近似或限制 |

## 数据形态决策表

等级：N=native，A=approximated；Excel 的 A 可为原生图表辅助列近似或可编辑单元格布局。逐图及混合视图差异以 catalog 为准。

| 数据形态 | 推荐图 | Excel | PNG/SVG | HTML |
|---|---|---|---|---|
| 单类别+单数值、排名 | c13 / c15 | N | N | N |
| 逐项贡献累计到总计 | c05 | A，辅助列堆叠图 | N | A |
| 跨期构成占比 | c03 / c18 | N / N | N | A / N |
| 两维定位+规模 | c06 | N | N | N |
| 市场×指标圆点 | c08 | A，气泡图+文本表 | N | A |
| 时间序列、指数对标 | c27 | A | N | A |
| 多期分组柱、阶段分布 | c30 / c36 | A | N | A |
| 百分比仪表/矩阵 | c14 / c32 | N / A | N | N / N |
| 路线图、KPI卡片、技术栈 | c07 / c09 / c11 / c20 / c21 | A，单元格布局 | N | A，交互表格 |
| 采纳/品类/战场矩阵 | c10 / c17 / c28 / c31 | A，单元格布局 | N | A，交互表格 |
| 流向、驱动树、冰山信息图 | c23 / c25 / c37 | A，节点图及单元格/边清单 | N | A |
| 变宽占比柱、多面板、点分布 | c38 / c39 / c40 | A / N / N | N | A / A / N |

该表用于选图；不能把某张图的字段照搬到另一张图。完整 40 张见 catalog。

## 使用流程

1. 读取对应 JSON spec（`chartlib/specs/<id>.json`）及 `examples/cXX.json`。确认字段、单位、必填项；保留来源，c38–c40 示例是合成数据。输入可为 dict/JSON、DataFrame、CSV、Excel。表格输入明确映射列，嵌套映射见 [INPUTS.md](INPUTS.md)。不猜测百分数与小数比例。
2. 使用统一入口导出。所有相对路径以 skill 根目录为起点；也可先安装包。

   ```python
   from chartlib import render
   result = render("c13", {"items": [{"label": "部门A", "value": 12}]},
                   path="out/chart.xlsx", style={"title": "收入"})
   print(result.to_dict())
   ```

   `output` 可为 `xlsx|png|svg|html`，省略时取文件后缀，否则默认 xlsx。`style` 接受主题 token、字体、dpi 和各图原有参数。`figsize` 仅控制静态图。多图使用 `render_workbook([ChartRequest(...)], path)`。CLI 见 [README.zh-CN.md](README.zh-CN.md)。
3. Excel 中编辑「数据」原始列，派生列由公式计算。原生图表使用动态命名区域，连续追加且不超过 capacity 时扩展；信息图展示布局新增行或节点/系列变化需要重新生成。参数标题与图表绑定；其他参数修改使用 `refresh_workbook(旧路径, 新路径)`。不要覆盖输入文件。
4. 检查 `result.warnings`。`approximated/worksheet` 是可编辑信息布局；复杂地图弧线等不保证还原。当前 40 张均有可编辑 Excel 表示；无法保留的几何须主动说明并给出原图 PNG/SVG 对照。`fallback="error"` 可拒绝近似，禁止静默忽略数据。
5. 检查输出中的数值、缺失值、中文字体、图例及裁剪。SVG 文字可编辑但目标软件须有字体。HTML 内嵌脚本，无 CDN。Excel/WPS 兼容性要区分 OOXML 回读与真实客户端检查，已知范围见 [validation/REPORT.md](validation/REPORT.md)。

原有 `from charts import render_chart` 及每图 `render(...)` 继续返回 Figure；不要将新文件 API 的返回值当 Figure。版本变更见 [MIGRATION.md](MIGRATION.md)。新增图和维护验证见 [ARCHITECTURE.md](ARCHITECTURE.md)。
