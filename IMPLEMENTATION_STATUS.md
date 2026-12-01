# v2.0.0 implementation status

All 40 existing chart templates now have JSON specifications and XLSX/PNG/SVG/HTML exports. Information layouts use editable worksheet approximations. Existing Python module signatures and Figure-returning APIs are retained.

Completed: shared facts and numerical operators, openpyxl workbook renderer and refresh, Matplotlib adapter, offline HTML, explicit input mapping and CLI, bilingual documentation, regenerated screenshots/catalog, four samples per format and a multi-chart workbook, requirements groups and CI/release workflows.

Verification: 102 tests and 62 subtests pass; 160 legacy original/random renders; 160 original format exports; 960 boundary exports and 320 expected rejections; all 40 final XLSX files opened/recalculated in Excel 16.0 with chart/series counts retained; representative actual edit/append check passed. Three independent review findings were fixed and regression-tested.

Known limits: WPS and actual browser interactions are not verified; cross-format decoration/layout is approximate; infographic presentation structure requires regeneration. See chart-library-skill/validation/REPORT.md for evidence and per-chart differences.

The implementation is prepared on feature/v2-multi-renderer for review. Formal tag/release publishing belongs after PR merge and passing CI; do not interpret local results as remote CI success.
