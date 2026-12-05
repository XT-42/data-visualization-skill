"""Generate PNG / HTML / XLSX samples for every chart asset via the engine."""
import json
import os
import sys
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "renderers"))
import engine

CHARTS = os.path.join(ROOT, "charts")
OUT = os.path.join(ROOT, "assets", "samples")


def main():
    ok, fail = [], []
    for cid in sorted(os.listdir(CHARTS)):
        cdir = os.path.join(CHARTS, cid)
        if not os.path.isdir(cdir):
            continue
        dna = json.load(open(os.path.join(cdir, "chart-dna.json"), encoding="utf-8"))
        data = json.load(open(os.path.join(cdir, "data.json"), encoding="utf-8"))
        outdir = os.path.join(OUT, cid)
        try:
            paths = engine.render_all(cid, data, dna, outdir)
            sizes = {k: os.path.getsize(v) for k, v in paths.items()}
            ok.append((cid, sizes))
            print("OK", cid, sizes)
        except Exception as e:
            fail.append((cid, str(e)))
            print("FAIL", cid, e)
            traceback.print_exc()
    print(f"\n{len(ok)} ok, {len(fail)} fail")
    json.dump({"ok": [c for c, _ in ok], "fail": fail},
              open(os.path.join(ROOT, "assets", "sample_report.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()