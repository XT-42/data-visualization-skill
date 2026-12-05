# Data Visualization Skill · v2.1.0

本次新增 [Chart DNA 可视化 Skill](chart-dna-viz/README.md)，来源于用户提供的 `可视化v1` 文件夹，包含42张图、12层DNA、PNG/HTML/XLSX引擎及示例。

- [新 Skill 入口](chart-dna-viz/SKILL.md)
- [42图索引](chart-dna-viz/chart-catalog.json)
- [格式能力矩阵](chart-dna-viz/references/能力矩阵.md)
- [新 Skill 发布检查](chart-dna-viz/RELEASE_VALIDATION.md)

新 Skill 的 Excel 分级为17 native、15 partial、10 unsupported（仅数据表）；内部协议/Skill版本保留1.0.0。仓库发布版本为2.1.0。旧40图包和接口继续位于 `chart-library-skill/`，两个包可分别下载使用。新包的XLSX使用xlsxwriter，openpyxl用于回读检查；旧包仍使用openpyxl。原质量评分的视觉项是estimated，不作为逐像素验收证明。

## 原 v2.0.0 图表库

v2.0.0 extends the existing chart library to all 40 charts with Excel-first editable output, Python APIs, PNG/SVG and offline HTML.

- [安装与中文调用说明](chart-library-skill/README.zh-CN.md)
- [English README](chart-library-skill/README.md)
- [完整目录、截图、schema、参数](chart-library-skill/catalog.md)
- [验证结果与已知差异](chart-library-skill/validation/REPORT.md)
- [迁移说明](chart-library-skill/MIGRATION.md)
- [Git / PR / release commands](RELEASING.md)

Install or register the `chart-library-skill/` directory as the skill. Original source documents and historical comparison notes remain available; the v2 catalog and validation report describe current behavior.
