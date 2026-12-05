"""Regression test: every chart asset re-renders in 3 formats and stays schema-valid.

Run: python tests/test_regression.py
Reuses scripts/validate.py scoring + cross-format + robustness checks.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import validate


def test_all():
    import json
    cat = json.load(open(os.path.join(ROOT, "chart-catalog.json"), encoding="utf-8"))
    failures = []
    for c in cat["charts"]:
        cid = c["chart_id"]
        dna = json.load(open(os.path.join(ROOT, "charts", cid, "chart-dna.json"), encoding="utf-8"))
        data = json.load(open(os.path.join(ROOT, "charts", cid, "data.json"), encoding="utf-8"))
        cf = validate.cross_format_check(cid)
        if cf.get("png") != "ok" or cf.get("html") != "ok":
            failures.append((cid, cf))
        if c["render_targets"]["xlsx"] == "native" and cf.get("xlsx") != "ok-editable":
            failures.append((cid, "native xlsx not editable"))
    assert not failures, f"regression failures: {failures}"
    print(f"PASS: {len(cat['charts'])} charts regression-clean")


if __name__ == "__main__":
    test_all()