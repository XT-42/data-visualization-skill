import json, os, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cat = json.load(open(os.path.join(ROOT, "chart-catalog.json"), encoding="utf-8"))
lines = ["# 图表支持能力矩阵", "", "| chart_id | 名称 | family | 主题 | PNG | HTML | XLSX |", "|---|---|---|---|---|---|---|"]
for c in cat["charts"]:
    rt = c["render_targets"]
    lines.append(f"| {c['chart_id']} | {c['chart_name']} | {c['family']} | {c['theme']} | {rt['png']} | {rt['html']} | {rt['xlsx']} |")
lines += ["", "native=原生支持；partial=条件格式/部分；unsupported=仅数据表（信息图非原生可编辑）。",
          f"合计 {cat['count']} 图。PNG/HTML 全部 native；XLSX 见上表。"]
open(os.path.join(ROOT, "references", "能力矩阵.md"), "w", encoding="utf-8").write("\n".join(lines))
# spot check: c05 xlsx has native chart xml; c27 html has svg
sx = os.path.join(ROOT, "assets", "samples", "c05_waterfall_cagr", "c05_waterfall_cagr.xlsx")
z = zipfile.ZipFile(sx)
charts = [n for n in z.namelist() if "charts/chart" in n]
print("c05 xlsx native chart parts:", charts)
sh = os.path.join(ROOT, "assets", "samples", "c27_tsr_index_lines", "c27_tsr_index_lines.html")
txt = open(sh, encoding="utf-8").read()
print("c27 html has svg:", "<svg" in txt, "| has data json:", "chart-data" in txt, "| bytes:", len(txt))
# count xlsx support levels
from collections import Counter
print("xlsx support:", Counter(c["render_targets"]["xlsx"] for c in cat["charts"]))
print("matrix written")