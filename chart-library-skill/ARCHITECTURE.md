# 架构与扩展

v2 沿用原有 `charts/c01...c40` 的 Matplotlib 实现；新的文件 API 通过同一份 spec、输入验证与语义数据表驱动 Excel 和 HTML。未引入通用场景图或重写旧布局。

```text
JSON spec + dict/JSON/DataFrame/CSV/Excel
                  │ inputs.py：显式映射、数值转换与有限性检查
                  ▼
prepare.py → PreparedChart(data, style, spec, tables, views, warnings)
                  │
       ┌──────────┼─────────────┐
       ▼          ▼             ▼
excel_renderer mpl_renderer  html_renderer
openpyxl       原模块 Figure  Plotly / HTML table
       │          │             │
      XLSX       PNG/SVG        单文件 HTML
```

## 核心数据结构

- `DataTable`：列定义、规范化行、派生列表达式、每行源 JSON Pointer。Excel 数据区、HTML 数据表、数值断言使用这些事实表。
- `views`：有限种语义视图（bar/barh/stacked/stacked_barh/line/area/bubble/scatter/donut/table），引用事实表列，不复制数据。渲染器处理布局与输出特性。
- `transforms.py`：累计、差分、占比、气泡面积等有限运算。相同表达式由 Python 求值并编译为 Excel 公式，避免运行任意表达式。
- `source_paths`：保存派生表与原始嵌套数据的明确映射。刷新仅写回有映射的原始单元格；无映射改动/结构变化明确拒绝。
- 原有 Matplotlib 模块保留独立函数签名和布局，数值变换逐步使用相同 helper。它们保留布局代码，因此不会宣称所有装饰和参数在三种渲染器中完全一致。

## 模块所有权

| 模块 | 职责 |
|---|---|
| `specs/*.json`, `registry.py` | 唯一新注册源、别名、schema、样式默认值、支持能力 |
| `inputs.py` | 外部输入、表格列映射、类型规范化 |
| `prepare.py` | 每图语义适配、单位与派生事实、源字段映射 |
| `transforms.py` | 小型运算集及 Excel 公式编译 |
| `renderers/` | 各格式图形、布局、字体和序列化 |
| `api.py`, `__main__.py` | 目标路径、原子写入、结果、CLI |
| `charts/`, `themes/` | 兼容旧 API、原图静态布局、共享主题 token |

Excel 将每个事实表放在独立 Sheet，避免一张表增长覆盖另一张。命名区域使用容量内有界 INDEX/COUNTA，兼容无需动态数组函数的客户端。键列必须连续非空；公式列预填到 capacity。工作表 Table 的初始范围与图表动态名称分别管理。隐藏元数据分块写入，避免 Excel 单元格长度截断。布局与数据的增长能力分开报告。

## 新增图表

1. 添加 `charts/cXX_name.py` 和 `examples/cXX.json`，遵循已有 Figure 签名风格。
2. 添加 spec，写清必填/可空字段、单位、示例、参数、能力及近似说明。`charts` 注册表自动读取 spec。
3. 在 `prepare.py` 增加语义适配及源 JSON Pointer，优先复用既有视图与表达式；不在三个渲染器内分别编写相同业务变换。
4. 用原样例、随机/边界数据验证每种格式。复杂布局优先可编辑单元格或辅助列；若只能图片降级，记录 `image-fallback` 和原因，不能静默跳过。
5. 运行 `scripts/build_catalog.py` 更新目录，更新验证记录。当前集合的测试范围固定 40 张；扩展时同时扩大用例清单。

## 新增格式

实现消费 `PreparedChart` 的 renderer，由 `api.py` 路由。返回 `level/kind/warnings/details`，输出失败时保留目标原文件。对不支持的 view 明确报错或记录降级；不要伪装成正常 native 输出。

## 兼容边界

原函数签名和调用方式不变；新严格 schema 仅在新文件 API 边界执行。运行时最低 Python 3.10。数字单位不自动转换。主题 token 共享，但图例、轴、复杂标注、尺寸只保证各 renderer 支持的子集。Matplotlib 仍保留部分布局硬编码，以避免本次增量改造破坏原图；并非所有重复代码已消除。
