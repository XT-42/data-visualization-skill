# 跨平台适配说明

核心基础：通用 SKILL.md + JSON Schema + Python（matplotlib/xlsxwriter/openpyxl）+ 标准文件格式。
不依赖特定 AI 模型或私有工具。各平台调用前检测能力，缺失时用兼容方案或如实告知限制。

## 能力检测清单
- 文件读取权限 · PDF/HTML 解析 · Python 或 Node 执行 · 图表渲染 · Excel 生成 · 本地写入导出。

## Codex / Claude Code
- 具备 Python 执行与文件读写。直接 `sys.path.insert(0,"renderers"); import engine`。
- PDF 取证用 `pymupdf`（pip install pymupdf）；无网络时用本地矢量解析。
- 调用：`engine.render_all(chart_id, data, dna, out_dir)`。

## Qoder / 千问办公（QwenWork）
- 沙箱 bash 对内联绝对路径环境变量赋值可能拦截：用 `dir_path` 参数 + 相对路径，
  或 `export VAR=相对路径`。matplotlib 缓存指向已存在目录避免重建卡顿。
- 大量渲染用后台任务（background_bash）避免请求超时；`PYTHONUNBUFFERED=1` 便于看进度。
- 多模态目检前把图片副本复制到会话工作区；网关偶发 503 时以渲染测试+对比图兜底。
- 交付副本用相对路径 cp 到 outputs，再 present_files。

## WorkBuddy
- 若具备 Python：同 Codex 流程。
- 若仅 Node：PNG 后端不可用，改用 HTML(SVG) 渲染 + 浏览器导出 PNG；XLSX 用 exceljs 适配
  （需另写 adapters/workbuddy_xlsx.js，当前未提供，标 unsupported）。

## 通用降级策略
- 缺 matplotlib：仅输出 HTML(SVG) + XLSX；PNG 标 unsupported。
- 缺 xlsxwriter：XLSX 标 unsupported，提供 CSV 数据 + HTML。
- 缺 PDF 解析：请用户提供已渲染页面图片或矢量 SVG。
- 任何缺失能力如实告知，不伪造文件或测试通过。