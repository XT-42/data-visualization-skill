# Changelog

## v2.1.0 — 2026-12-05

- 新增用户提供的 chart-dna-viz Skill：42图、12层DNA、三格式引擎、样例、适配说明和来源清单。
- 保留 chart-library-skill 的40图 API 与历史版本。
- 新包声明 Excel 17 native / 15 partial / 10 unsupported，未将数据表声明为原生图表。
- 新增独立CI：重新生成126个文件、验证42份Schema、检查native Excel图表部件及回归检查。
- Release同时提供新旧两个Skill包及各自SHA-256。


## v2.0.0 — 2026-12-01

### Added

- Unified `chartlib.render`, multi-chart workbooks, refresh API and CLI for all 40 charts.
- JSON specifications with schemas, examples, theme defaults and renderer capability grades.
- Editable Excel charts and worksheet approximations using openpyxl; dynamic named ranges and derived formulas; data, chart, instructions and parameter sheets.
- DataFrame/CSV/Excel/JSON input with explicit field mapping; offline Plotly/HTML-table output.
- Original and boundary format matrices, client acceptance script, bilingual documentation, generated catalog and versioned examples.

### Changed

- Existing 40 modules are registered from the specs. Legacy Figure-returning APIs and signatures remain available.
- Shared numerical helpers cover cumulative sums, nonnegative composition normalization, logarithmic bubble area and diameter-to-area conversion.
- Corrected growth-decomposition scaling, negative waterfall bounds, benchmark domains, missing-value labels, multi-panel spacing, dot placement and Chinese/SVG font handling.
- CI validates the library on pull requests. Release publishing runs on version tags after tests, rather than automatically publishing any main-branch VERSION edit.

### Compatibility and limits

- Minimum Python is now 3.10. New file APIs enforce schemas and mappings; malformed input may now be explicitly rejected. See MIGRATION.md.
- Excel infographics and custom geometry use documented editable approximations. Static exports have a 40-megapixel limit. Structural worksheet-layout edits require regeneration.
- WPS client behavior and actual browser interactions remain unverified in this environment. Microsoft Excel acceptance scope and all format/boundary outcomes are recorded in the validation report.

## v1.0.0

Initial release of the snapshot with 37 validated chart examples. Historical source templates also contained c38–c40; v2 adds their examples, registry entries and multi-format coverage.
