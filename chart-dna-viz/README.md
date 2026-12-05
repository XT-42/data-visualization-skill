# chart-dna-viz — Chart DNA 专业图表资产库 V1.0

按《Chart DNA — 专业数据可视化图表取证、迁移与 Skill 构建协议 V1.0》构建的通用数据可视化 Skill。
从 11 份 BCG / 麦肯锡报告提取 **42 个代表图表**，每个图表具备 **12 层 Chart DNA**、参数化数据契约，
并支持 **Excel（可编辑）/ HTML（离线交互）/ PNG（高清）** 三种输出。

## 核心能力
- 批量学习 PDF 参考图表，精确提取结构 / 设计语言 / 色彩 / 数据逻辑（矢量取证，非截图模仿）。
- 数据 / 样式 / 计算逻辑 / 渲染代码完全解耦——换任意符合契约的新数据即可重新生成。
- 按数据特征与分析目的自动匹配图表（见 `chart-catalog.json` + SKILL.md 选择指南）。
- 三格式渲染：`renderers/engine.py`。
- 持续学习 / 增量更新 / 版本管理 / 质量回归（`scripts/`、`tests/`、`CHANGELOG.md`）。

## 目录结构
```
可视化v1/
├── SKILL.md                  # 技能入口：触发/流程/选图/输出规则（按需加载）
├── chart-catalog.json        # 42图索引 + 三格式支持能力
├── chart-dna.schema.json     # 统一 12层 DNA JSON Schema
├── style-registry.json       # 7主题精确色板（矢量提取）
├── charts/<chart_id>/        # 每图资产
│   ├── chart-dna.json        #   12层 DNA + 溯源标记 + 质量评分
│   └── data.json             #   可替换示例数据（符合数据契约）
├── renderers/
│   ├── engine.py             #   PNG/HTML/XLSX 渲染引擎
│   └── png_legacy/           #   高保真 PNG 后端（42个验证模块 + 主题）
├── scripts/                  # build_dna / generate_samples / validate
├── adapters/                 # Codex/Claude/Qoder/千问办公/WorkBuddy 适配
├── tests/                    # 质量回归
├── assets/samples/<id>/      # 每图 png/html/xlsx 样例 + 鲁棒性渲染
├── references/采集清单.md     # 文件与页面采集清单 + 提取状态
├── CHANGELOG.md
└── README.md
```

## 快速开始
```python
import sys, json
sys.path.insert(0, "renderers")
import engine
cid = "c05_waterfall_cagr"
dna  = json.load(open(f"charts/{cid}/chart-dna.json", encoding="utf-8"))
data = json.load(open(f"charts/{cid}/data.json", encoding="utf-8"))  # 换成你的数据
engine.render_all(cid, data, dna, "out/")   # → out/<id>.png / .html / .xlsx
```
依赖：`matplotlib`, `xlsxwriter`, `openpyxl`, `jsonschema`（`pip install matplotlib xlsxwriter openpyxl jsonschema`）。

## 三格式支持
| 格式 | 引擎 | 说明 |
|---|---|---|
| PNG | matplotlib（2x密度） | 全部 native；透明背景可选；复用验证模块保证保真 |
| HTML | 离线 SVG + 内嵌数据 + 悬停提示 | 全部 native；响应式 viewBox；无外部 API |
| XLSX | xlsxwriter | bar/line/pie/area/scatter 原生可编辑；表格/热力条件格式(partial)；信息图仅数据表(unsupported) |

## 质量与诚实
- 每图百分制评分（数据30/结构25/视觉20/布局15/复用10），见 `assets/quality_report.json`。
- 参数溯源 observed/derived/estimated/proposed/null；视觉一致性主观项标 estimated，像素差标 untested。
- 一票否决：数据错误 / 文件无法打开 / Excel 可编辑性虚假声明 / 严重文字重叠。

## 来源报告（11份）
BCG：Global Wealth Report 2025/2026、2026 Retail Predictions、AI in CPG & Retail、
Global Payments Report 2026、Global Consumer Radar、The Widening AI Value Gap。
麦肯锡：Global Trade 2026 update、State of Fashion 2026、State of the Consumer 2026、
State of Grocery Retail Europe 2026。

## 版权
仅复刻图表形式与设计语言；示例数值来自公开报告并标注来源；战略框架文字已通用化。
源报告商标/版权归原作者。字体为替代假设（源字体专有不可复用）。