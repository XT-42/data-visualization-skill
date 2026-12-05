import json, os, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cat = json.load(open(os.path.join(ROOT, "chart-catalog.json"), encoding="utf-8"))
bad = []
for c in cat["charts"]:
    if c["render_targets"]["xlsx"] != "native":
        continue
    cid = c["chart_id"]
    p = os.path.join(ROOT, "assets", "samples", cid, cid + ".xlsx")
    try:
        z = zipfile.ZipFile(p)
        parts = [n for n in z.namelist() if "charts/chart" in n]
        if not parts:
            bad.append(cid)
            print("NO-CHART", cid)
    except Exception as e:
        bad.append(cid); print("ERR", cid, e)
print("native charts missing real chart:", bad)