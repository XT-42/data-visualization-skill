"""Robustness tests: every chart renders with (a) original example data,
(b) seeded random data of varying sizes / missing values / extremes.

Run:  python tests/test_all.py          (plain script, writes PNG evidence)
Or:   pytest tests/test_all.py          (if pytest installed)
"""
import json
import os
import random
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from charts import CHARTS
from charts._common import save
import random_data

OUT = os.path.join(ROOT, "tests", "output")


def _check(fig, cid):
    assert fig is not None, f"{cid}: render returned None"
    assert len(fig.axes) >= 1, f"{cid}: no axes"
    fig.canvas.draw()  # force full render to surface layout errors


def run_chart(cid, mod, data, tag):
    fig = mod.render(data)
    _check(fig, cid)
    save(fig, os.path.join(OUT, f"{cid}_{tag}"), formats=("png",))
    plt.close(fig)


def run_all(seed=42):
    os.makedirs(OUT, exist_ok=True)
    results = []
    for cid, mod in CHARTS.items():
        short = cid.split("_")[0]
        with open(os.path.join(ROOT, "examples", short + ".json"),
                  encoding="utf-8") as f:
            original = json.load(f)
        run_chart(cid, mod, original, "original")
        for k in range(3):
            random.seed(seed + k)
            run_chart(cid, mod, random_data.GENERATORS[short](), f"random{k+1}")
        results.append((cid, "PASS"))
        print(f"PASS {cid} (original + 3 random)")
    return results


def test_all():
    assert all(s == "PASS" for _, s in run_all())


if __name__ == "__main__":
    run_all()
    print("ALL CHARTS PASS")