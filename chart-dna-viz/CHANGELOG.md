# CHANGELOG

## V1.0.0 (2026-12-05)
首次按《Chart DNA 协议 V1.0》构建。

### 新增
- 工程骨架：SKILL.md / chart-catalog.json / chart-dna.schema.json / style-registry.json /
  charts / renderers / scripts / adapters / tests / references。
- 12层 Chart DNA Schema（含 observed/derived/estimated/proposed/null 溯源约定）。
- 7 主题精确色板注册表（bcg_green/bcg_dark/bcg_retail/bcg_cgf/bcg_payments/bcg_consumer/mckinsey），
  色值从 PDF 矢量填充精确提取。
- DNA 驱动三格式渲染引擎 `renderers/engine.py`：
  - PNG：matplotlib 2x 密度，复用 42 个已验证高保真模块。
  - HTML：离线 SVG + 内嵌数据 JSON + 悬停提示，响应式。
  - XLSX：xlsxwriter 原生图表（bar/line/pie/area）+ 条件格式数据条/色阶；信息图如实标 unsupported。
- 42 个图表资产（charts/<id>/chart-dna.json + data.json），全部通过 Schema 验证。
- 三格式样例输出（assets/samples/<id>/）。
- 质量验证脚本（百分制 + 跨格式 + 鲁棒性），质量报告 assets/quality_report.json。
- 采集清单 references/采集清单.md；平台适配 adapters/。

### 来源
11 份 BCG/麦肯锡报告（详见 README）。本次按用户确认范围提取关键代表图表（非逐页全量）。

### 已知限制 / 待完善
- 视觉一致性主观项标 estimated，像素级 diff 标 untested（未执行自动像素比对）。
- C38 Marimekko 段比例、C40 点值、C42 的 2025 分量为几何反解/估计（DNA 中已标 estimated）。
- 信息图类（cards/tree/flow/iceberg/roadmap/techstack）XLSX 仅数据表，非原生可编辑图表。
- 完整报告（State of Fashion 143页等）的其余图表未纳入，可增量学习。

### 质量修正（V1.0.0 内）
- 审计发现 c01/c02/c03/c05/c34 标称 native 但 XLSX 缺原生图表部件（虚假声明风险）：
  为 c01/c02/c03/c34 补充 tabular 映射生成真实原生图表；c05 瀑布图 xlsxwriter 无原生支持，
  诚实降级为 unsupported（仅数据表）。复审后所有 native 图均含真实 chart 部件。
- c41 数据条表格高值单元格数值被条遮挡：预留右侧数值区+白底，复核清晰可读。
- 最终：42图回归通过，平均质量 99.0/100；XLSX 17 native / 15 partial / 10 unsupported。