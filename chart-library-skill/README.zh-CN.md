# chart-library-skill · v2.0.0

在已有图表库上增量升级：全部 40 张图支持 Python 调用，并输出 Excel、PNG、SVG、离线交互 HTML。默认输出优先级 **Excel > PNG > SVG > HTML**。原有函数签名、别名及 Figure 返回方式保留；原 37 份数据保留来源，c38–c40 为明确标注的合成示例。

[全部图表、截图、字段与参数](catalog.md) · [迁移说明](MIGRATION.md) · [验证报告](validation/REPORT.md) · [English](README.md)

## 安装

在本目录使用 Python 3.10 或以上版本：

```bash
python -m pip install -e .
python -m pip install -e ".[data,html,dev]"
```

核心依赖：Matplotlib、NumPy、openpyxl、Pillow、jsonschema。pandas 仅用于 DataFrame 输入，Plotly 用于交互图，pytest 用于测试。也可分别安装 `requirements.txt`、`requirements-data.txt`、`requirements-html.txt`、`requirements-dev.txt`。

Excel **只使用 openpyxl**：同时支持生成和读取工作簿，便于读取用户修改的数据与参数后再生成。生成文件不要求安装 Excel/WPS。

## 同一份数据，四种文件

```python
from chartlib import render

data = {"items": [{"label": "甲部门", "value": 12}, {"label": "乙部门", "value": 18}]}
render("c13", data, path="out/收入.xlsx")
render("c13", data, output="png", path="out/收入.png", style={"dpi": 200})
render("c13", data, output="svg", path="out/收入.svg")
render("c13", data, output="html", path="out/收入.html", offline=True)
```

输入支持 dict、JSON 字符串/路径、DataFrame、CSV、`.xlsx` 路径。表格输入须明确字段映射，避免猜错指标口径：

```python
render("c13", "我的数据.xlsx", mapping={
    "sheet": "收入明细", "items": {"label": "部门", "value": "收入"}
}, path="out/收入图.xlsx")
```

多表和嵌套映射见 [INPUTS.md](INPUTS.md)。输入文件不会被覆盖。Excel 公式输入需要已保存的计算缓存，本库不计算任意 Excel 公式。

## 编辑 Excel 与多图工作簿

```python
from chartlib import ChartRequest, render_workbook, refresh_workbook

render_workbook([
    ChartRequest("c13", data, style={"title": "部门收入"}),
    ChartRequest("c05", data, style={"title": "贡献分解"}),
], "out/分析.xlsx", capacity=1000)
refresh_workbook("out/分析-已编辑.xlsx", "out/分析-刷新.xlsx")
```

含「数据」「图表」「说明」「参数」Sheet，多份数据表依次使用「数据_02」等名称。表头批注提供类型和示例。编辑原始列，派生列由公式计算。原生图表绑定动态命名区域，默认预留 10,000 行；追加数据须连续并填写原始键列，避免空白分隔行。派生列预填至 capacity。Excel Table 记录初始数据区域，**图表扩展由动态命名区域驱动，不依赖初始 Table 范围**。

信息图用可编辑、链接到数据区的单元格近似，展示布局的行数不会自动增加。新增/删除行、板块、节点或系列时，从更新后的输入重新生成。`refresh_workbook` 支持有源字段映射的值/文本修改及参数修改；不支持的结构变化或无映射修改会明确报错。参数页标题与图表标题绑定，其他样式修改需刷新。请保留隐藏的 `_chartlib_meta` 元数据页。

catalog 逐图标注 `native`、`approximated/chart`、`approximated/worksheet`。当前全部 40 张 Excel 均有可编辑表示，无必须以图片交付的图。地图、连线和复杂标注会简化；`fallback="error"` 可拒绝近似，且不会替换已有文件。

## 命令行与旧调用

```bash
python -m chartlib render --chart c13 --data sales.xlsx --mapping mapping.json --out out/chart.xlsx
python -m chartlib render --chart c05 --data examples/c05.json --out out/chart.svg
python -m chartlib render --chart c06 --data examples/c06.json --out out/chart.html --offline
python -m chartlib refresh --data out/edited.xlsx --out out/refreshed.xlsx
```

已安装的 `chartlib` 命令等价于 `python -m chartlib`；详见子命令 `--help`。

```python
from charts import render_chart
from charts._common import save
fig = render_chart("c05", {"items": [{"label": "A", "value": 5}]},
                   title="增长贡献", theme="bcg_green")
save(fig, "out/旧接口", formats=("png", "svg"))
```

新入口 `chartlib.render` 返回 `RenderResult`，旧入口返回 Matplotlib Figure。Python 最低版本和原有数值/布局修正见迁移说明。

## 字体、主题和限制

主题：`bcg_green`、`bcg_dark`、`bcg_retail`、`bcg_cgf`、`bcg_payments`、`bcg_consumer`、`mckinsey`。中文设置 `style={"font_family": ["Microsoft YaHei", "Noto Sans CJK SC", "DejaVu Sans"]}`，环境须安装相应字体。PNG 支持 `dpi`；SVG 保留可编辑文字节点，目标软件也须安装字体。`figsize` 单位为英寸，控制 PNG/SVG；Excel/HTML 按各自画布布局。静态输出超过 4000 万像素会明确报错，并建议拆分数据或使用 Excel/HTML。

HTML 将脚本与数据内嵌于单文件，无需 CDN。数值图支持提示、缩放、图例控制；信息图支持表格搜索和展开。复杂布局差异写入结果 warnings 和工作簿「说明」。本版 `offline=False` 也生成完整离线文件，含 Plotly 的 HTML 为数 MB。

## 验证与常见问题

运行 [English README](README.md) 的命令可复现测试。[验证报告](validation/REPORT.md) 区分逐图导出、边界检查、真实 Excel 客户端检查及未验证事项。空输入、无穷数明确拒绝；空值不伪装成有效数值，占比归一化按各图规则处理。

- **追加后为什么没扩展？** 原生图表要求连续键行且在 capacity 内；信息图展示布局和系列结构变更需要重新生成。
- **WPS 是否验证？** 使用标准 OOXML，无宏、无外部数据链接；WPS 客户端渲染与动态名称须在具体版本验收，不能把 openpyxl 回读作为兼容证明。
- **与报告原图完全一致？** PNG/SVG 延续原布局，Excel/HTML 保留数据语义并简化特殊布局。支持等级与实际验证范围分开记录。
- **如何新增图/格式？** 新增 spec、语义适配和独立 Matplotlib 模块，复用渲染器；新格式增加对应渲染器。见 [架构说明](ARCHITECTURE.md)。

代码许可见 [LICENSE](LICENSE)。报告名称和原数据保留来源标注，本项目与出版方无隶属关系。
