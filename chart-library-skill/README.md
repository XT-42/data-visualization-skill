# chart-library-skill

BCG-style parameterized chart library · BCG 风格参数化图表库

37 chart templates reverse-engineered from seven BCG publications: *Global Wealth
Report 2025 & 2026*, *2026 Retail Predictions*, *AI in CPG & Retail* (CGF x BCG),
*Global Payments Report 2026*, *Global Consumer Radar*, and *The Widening AI
Value Gap / Build for the Future 2025*. Colors were extracted **exactly** from
the PDFs' vector fill data; geometry (bubble radii, dot diameters, bar scales,
line paths, heatmap cells) was calibrated against the original vector shapes.
Data and style are fully decoupled — feed any new data and get a
publication-style chart.

从 BCG《Global Wealth Report 2025/2026》《2026 Retail Predictions》《AI in CPG &
Retail》(CGF×BCG)《Global Payments Report 2026》《Global Consumer Radar》《The
Widening AI Value Gap / Build for the Future 2025》七份报告复刻的 37 种参数化图表
模板。配色从 PDF 矢量数据精确提取，气泡/圆点/条形/折线/热力格几何按原图标定。数据与
样式彻底解耦，换任意新数据即可出图。可被 Claude / Codex / DeepSeek / WorkBuddy /
千问办公等 agent 作为 Skill 调用。

## Charts 图表一览

| ID | Type 类型 | Original 原图 |
|---|---|---|
| c01 | Regional growth combo 区域增长组合图 | Exhibit 1, p5 |
| c02 | Ranked dual-year bars 排名双年份条形图 | Exhibit 2, p6 |
| c03 | Paired 100% stacked columns 双面板堆叠柱 | Exhibit 3, p7 |
| c04 | Dark range-bar table 深色区间条形表 | sidebar, p8 |
| c05 | Growth waterfall + CAGR 增长贡献瀑布图 | Exhibit 4, p12 |
| c06 | Bubble opportunity matrix 气泡机会矩阵 | Exhibit 5, p13 |
| c07 | Roadmap matrix 路线图矩阵 | Exhibit 6, p14 |
| c08 | Dot-size matrix table 圆点矩阵表 | Exhibit 7, p17 |
| c09 | KPI cards infographic KPI卡片信息图 | Exhibit 9, p18/21 |
| c10 | Value-chain heatmap 价值链热力矩阵 | Exhibit 10, p22 |
| c11 | KPI icon stat cards KPI图标统计卡 | Retail Predictions 01 |
| c12 | Before/after bars 前后对比比例条 | Retail Predictions 02 |
| c13 | Cohort vertical bars 单色竖条形图 | Retail Predictions 03 |
| c14 | Donut gauges 环形进度仪表 | Retail Predictions 04 |
| c15 | Top-highlight ranked bars 高亮排名横条 | Retail Predictions 05 |
| c16 | Diverging dual panel 发散双面板 | Retail Predictions 06 |
| c17 | AI adoption matrix AI采纳矩阵 | AI in CPG & Retail Ex1 |
| c18 | Maturity stacked bars 成熟度堆叠条 | AI in CPG & Retail Ex2 |
| c19 | Grouped range bars 分组区间条 | AI in CPG & Retail Ex3 |
| c20 | Today-future flow 流程对比 | AI in CPG & Retail Ex6 |
| c21 | Tech stack layers 技术栈分层 | AI in CPG & Retail Ex7 |
| c22 | Booking-center wide table 宽表 | Global Wealth 2025 Ex2 |
| c23 | Capital flow map 流向地图 | Global Wealth 2025 Ex3 |
| c24 | Growth decomposition 增长分解 | Global Wealth 2025 Ex4/5 |
| c25 | Driver tree 驱动树 | Global Wealth 2025 Ex6 |
| c26 | Forecast stacked + CAGR 预测图 | Global Payments 2026 Ex1 |
| c27 | TSR index lines 指数对标 | Global Payments 2026 Ex3 |
| c28 | Battleground matrix 战场矩阵 | Global Payments 2026 Ex5 |
| c29 | Diverging sentiment bars 发散情绪条 | Consumer Radar p2/p3 |
| c30 | Grouped period bars 多期分组柱 | Consumer Radar p4/p7 |
| c31 | Category heatmap 品类热力矩阵 | Consumer Radar p5 |
| c32 | Donut matrix 环形矩阵 | Consumer Radar p8 |
| c33 | Value multiples 价值倍数条 | AI Value Gap Ex1 |
| c34 | Value decomposition 价值分解 | AI Value Gap Ex3 |
| c35 | Workflow impact table 工作流表 | AI Value Gap Ex4 |
| c36 | Stage distribution 阶段分布 | AI Value Gap Ex8 |
| c37 | Iceberg + challenges 冰山+挑战 | AI Value Gap Ex10 |

Themes 主题: `bcg_green` (default) · `bcg_dark` · `bcg_retail` (C11–C16) ·
`bcg_cgf` (C17–C21) · `bcg_payments` (C26–C28) · `bcg_consumer` (C29–C37,
coral/red/tan/green).

See `catalog.md` for thumbnails, schemas and parameters.
缩略图、数据 schema 与参数说明见 `catalog.md`。

## Install 安装

```bash
pip install -r requirements.txt   # matplotlib, numpy, pandas
```

Python ≥ 3.9. No browser / network needed at render time.
渲染无需浏览器与网络。

## Quick start 快速开始

```python
import sys, json
sys.path.insert(0, ".")            # skill root
from charts import render_chart
from charts._common import save

data = json.load(open("examples/c05.json", encoding="utf-8"))
fig = render_chart("c05_waterfall_cagr", data,
                   title="My Growth Decomposition",
                   subtitle="Exhibit A",
                   source="Source: my data")
save(fig, "out/waterfall", formats=("png", "svg"))
```

Use your own data 换成自己的数据:

```python
import pandas as pd
from charts._common import df_to_records
df = pd.read_csv("my_contributions.csv")   # columns: label, value, cagr
fig = render_chart("c05", {"items": df_to_records(df), "total_label": "Total"})
```

Theme overrides 样式覆盖:

```python
fig = render_chart("c02", data, theme="bcg_dark")
fig = render_chart("c06", data, green_dark="#005577", font_title=18)
```

## For agents (Claude / Codex / DeepSeek / WorkBuddy / QwenWork)

Read `SKILL.md` — it contains the chart-selection guide and the exact
calling workflow. Point your harness's skill loader at this directory.

agent 调用：读取 `SKILL.md`（含选图指南与调用流程），将本目录注册为 skill 即可。

## Tests 测试

```bash
python tests/test_all.py    # 37 charts x (original + 3 random datasets)
python scripts/render_examples.py   # regenerate examples/output/
```

## Notes & assumptions 说明与假设

- Font: the PDF's proprietary *Henderson BCG Sans* is replaced by
  Arial/Helvetica (documented assumption). 中文回退 Microsoft YaHei。
- C01's world-map silhouette is replaced by a plain light band.
- C06 bubble sizes for 10 countries are exact (Exhibit 4); the other 10
  are estimates from vector radii (marked in `examples/c06.json`).
- Copyright: only chart FORM and visual style are replicated. Example
  figures are public report data with attribution; strategic framework
  texts (c07/c09/c10/c04 definitions) are genericized rewrites.
  仅复刻图表形式；数值示例标注来源，框架文字已通用化改写。

## License

MIT (template code). See `LICENSE`. Sample data remains attributed to
BCG Global Wealth Report 2026.