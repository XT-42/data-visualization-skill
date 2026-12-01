"""Random-data generators for robustness testing (different sizes, edge cases)."""
import random


def _regions(n):
    names = [f"Region {i+1}" for i in range(n)]
    return [{"name": nm,
             "usd": round(random.uniform(-3, 25), 1),
             "local": round(random.uniform(0, 15), 1) if random.random() > 0.15 else None,
             "cagr_usd": random.randint(2, 12),
             "cagr_local": random.randint(2, 12)} for nm in names]


def c01():
    n = random.randint(3, 10)
    regions = _regions(n)
    tables = [{"region": r["name"], "rows": [
        {"asset": a,
         "y2024": round(random.uniform(1, 300), 1),
         "y2025": round(random.uniform(1, 350), 1),
         "y2030": round(random.uniform(1, 500), 1),
         "growth": round(random.uniform(-5, 30), 1),
         "cagr": random.randint(1, 12)}
        for a in ("Financial assets", "Liabilities", "Real assets", "Net wealth")]}
        for r in regions[:4]]
    return {"regions": regions, "tables": tables}


def c02():
    n = random.randint(4, 15)
    rows = []
    for i in range(n):
        now = round(random.uniform(0.2, 5), 1)
        rows.append({"rank": i + 1, "name": f"Center {i+1}",
                     "v_now": now,
                     "v_future": round(now * random.uniform(1.0, 2.2), 1),
                     "cagr": random.randint(2, 12),
                     "growth_text": f"${random.randint(10, 300)}B | {random.uniform(1, 15):.1f}%",
                     "group": random.choice(["mature", "growth"])})
    rows.sort(key=lambda r: -r["v_now"])
    for i, r in enumerate(rows):
        r["rank"] = i + 1
    return {"rows": rows, "now_label": "2025", "future_label": "2030"}


def c03():
    panels = []
    for p in range(random.randint(1, 3)):
        nseg = random.randint(3, 8)
        segs = [{"label": f"Source {i+1}",
                 "values": [random.randint(1, 60), random.randint(1, 60)]}
                for i in range(nseg)]
        segs[0]["values"] = [random.randint(40, 70), random.randint(40, 70)]
        panels.append({"title": f"Hub {p+1}", "years": ["2025", "2030"],
                       "totals": [round(random.uniform(1, 5), 1),
                                  round(random.uniform(2, 8), 1)],
                       "segments": segs, "highlight": "max"})
    return {"panels": panels}


def c04():
    n = random.randint(5, 16)
    rows = []
    for i in range(n):
        lo = random.randint(50, 3000)
        rows.append({"market": f"Market {i+1}", "aum_min": lo,
                     "aum_max": lo + random.randint(10, 800),
                     "cagr": f"{random.randint(1, 25)}%",
                     "firms": f"{random.randint(50, 9000)}",
                     "definition": "Independent licensed advisory firms of various kinds"})
    rows.sort(key=lambda r: -r["aum_max"])
    return {"rows": rows}


def c05():
    n = random.randint(4, 14)
    items = [{"label": f"Item {i+1}",
              "value": round(random.uniform(-0.3, 2.5), 2),
              "cagr": random.randint(1, 15)} for i in range(n)]
    items[0]["value"] = round(random.uniform(1, 3), 2)
    return {"items": items, "total_label": "Total",
            "total_cagr": random.randint(3, 10), "cagr_header": "CAGR"}


def c06():
    n = random.randint(6, 30)
    return {"points": [
        {"label": f"Market {i+1}",
         "x": random.uniform(0, 100), "y": random.uniform(0, 100),
         "size": round(10 ** random.uniform(-2, 0.6), 3)} for i in range(n)],
        "x_title": "MATURITY", "y_title": "GROWTH",
        "size_legend": "Market size (log scale)"}


def c07():
    ns = random.randint(2, 4)
    nr = random.randint(2, 6)
    return {"stages": [f"Stage {j+1}: build and scale capabilities" for j in range(ns)],
            "rows": [{"capability": f"Capability {i+1}",
                      "cells": [[f"Action {k+1} for stage {j+1} with some longer descriptive text",
                                 f"Second action {k+1}"]
                                if random.random() > 0.1 else []
                                for j in range(ns)]}
                     for i, k in zip(range(nr), range(nr))]}


def c08():
    nc = random.randint(3, 9)
    return {"columns": [{"label": f"Market {j+1}"} for j in range(nc)],
            "rows": [
                {"metric": "Share under first-generation leadership", "mode": "dot",
                 "suffix": "%", "values": [random.randint(3, 90) for _ in range(nc)]},
                {"metric": "Share under next-generation leadership", "mode": "dot",
                 "suffix": "%", "values": [random.randint(3, 90) for _ in range(nc)]},
                {"metric": "Median leadership age", "mode": "text", "suffix": "",
                 "values": [random.randint(40, 85) for _ in range(nc)]}]}


def c09():
    nk = random.randint(2, 5)
    nc = random.randint(3, 9)
    return {"kpis": [{"value": f"{random.randint(5, 40)}%",
                      "label": f"KPI metric {i+1}", "note": "driver description"}
                     for i in range(nk)],
            "cards": [{"title": f"Value dimension {i+1}",
                       "body": "A description of the value dimension with enough words to wrap across several lines in the card.",
                       "tag": f"Tag line {i+1}"} for i in range(nc)],
            "banner": "Summary banner text describing the compounding effect across all dimensions.",
            "card_columns": 3}


def c10():
    ns = random.randint(4, 10)
    tiers = ["primarily_ai", "ai_augmented", "top_opportunity", "human_led"]
    return {"stages": [
        {"name": f"Stage {j+1} name", "unlock": f"{random.randint(10, 50)}%-{random.randint(51, 70)}%",
         "cells": {t: (f"Task {t} {j+1}" if random.random() > 0.15 else None)
                  for t in tiers}} for j in range(ns)]}


def c11():
    n = random.randint(2, 6)
    icons = ["clock", "smile", "cost", "%", None]
    return {"columns": min(n, 3), "stats": [
        {"value": f"{random.randint(5, 60)}%",
         "label": f"Metric number {i+1} with a longer name",
         "note": "A short explanatory note about this metric and its driver.",
         "icon": random.choice(icons)} for i in range(n)]}


def c12():
    vb = random.randint(10, 120)
    va = random.randint(1, 120)
    return {"caption": "Some duration comparison",
            "before": {"label": "2024", "value": vb, "unit": "minutes"},
            "after": {"label": "2025", "value": va, "unit": "minutes"},
            "direction": "auto"}


def c13():
    n = random.randint(3, 8)
    return {"items": [
        {"label": f"Cohort {i+1}", "sublabel": f"({18+i*10}-{27+i*10})",
         "value": random.randint(2, 60) if random.random() > 0.1 else None}
        for i in range(n)], "unit": "%", "legend": "Share"}


def c14():
    n = random.randint(1, 4)
    return {"gauges": [
        {"value": random.randint(0, 100),
         "label": f"Gauge caption {i+1} describing the measured share"}
        for i in range(n)]}


def c15():
    n = random.randint(4, 12)
    items = [{"label": f"Experience type {i+1}", "value": random.randint(20, 95)}
             for i in range(n)]
    return {"items": items, "highlight": "max", "unit": "%",
            "sort": random.choice([True, False])}


def c16():
    n = random.randint(3, 9)
    return {"left_title": "Change vs. previous year",
            "right_title": "Companion metric",
            "left_format": "{:+.1f}%", "right_format": "${:.1f}K",
            "categories": [
                {"label": f"Format {i+1}",
                 "diverging_value": round(random.uniform(-8, 12), 1),
                 "companion_value": round(random.uniform(30, 150), 1)}
                for i in range(n)]}


def c17():
    ns = random.randint(1, 3)
    sections = []
    for s in range(ns):
        stages = []
        for st in range(random.randint(2, 4)):
            cases = [{"label": f"Use case {st+1}-{k+1} name",
                      "status": random.choice(["few_started", "mostly_scaled"])}
                     for k in range(random.randint(2, 4))]
            stages.append({"name": f"Stage {st+1}", "cases": cases})
        sections.append({"name": f"Section {s+1}", "stages": stages})
    return {"sections": sections}


def c18():
    ng = random.randint(2, 4)
    groups = []
    for g in range(ng):
        vals = [random.randint(5, 70) for _ in range(3)]
        groups.append({"name": f"Group {g+1}", "segments": [
            {"label": lab, "value": v} for lab, v in
            zip(["Behind", "Explorers", "Scaling"], vals)]})
    return {"groups": groups}


def c19():
    ng = random.randint(1, 3)
    groups = []
    for g in range(ng):
        items = [{"label": f"Process {k+1}", "min": random.randint(20, 100),
                  "max": random.randint(110, 200)} for k in range(random.randint(2, 4))]
        items.append({"label": "Emerging area", "text": "Too early to tell"})
        groups.append({"name": f"Group {g+1}", "items": items,
                       "total": {"label": "Total", "min": 200, "max": 400}})
    return {"groups": groups, "unit": "bps"}


def c20():
    def steps():
        return [{"title": f"Step {k+1} title", "body": "A description of this step in the process model."}
                for k in range(random.randint(2, 4))]
    return {"left": {"title": "Current manual process", "steps": steps()},
            "right": {"title": "Future orchestrated model", "steps": steps()}}


def c21():
    n = random.randint(3, 6)
    return {"layers": [{"name": f"Layer {i+1}", "examples": "Tool A, Tool B, Tool C",
                        "note": "Strategy note for this layer of the stack."}
                       for i in range(n)]}


def c22():
    n = random.randint(4, 12)
    rows = []
    for i in range(n):
        s24 = round(random.uniform(0.3, 3), 1)
        rows.append({"name": f"Center {i+1}",
                     "group": random.choice(["mature", "growth"]),
                     "sizes": {"2019": round(s24 * 0.8, 1), "2024": s24,
                               "2029": round(s24 * 1.3, 1)},
                     "growth_abs": random.randint(20, 250),
                     "growth_pct": round(random.uniform(2, 12), 1),
                     "cagr": round(random.uniform(2, 8), 1),
                     "top_source": random.choice(["Western Europe", "Asia-Pacific", "North America"])})
    return {"years": ["2019", "2024", "2029"], "rows": rows}


def c23():
    nn = random.randint(3, 6)
    nodes = [{"label": f"Hub {i+1}", "x": random.uniform(15, 85),
              "y": random.uniform(25, 75), "cagr": round(random.uniform(3, 8), 1),
              "inflow": random.randint(100, 900)} for i in range(nn)]
    flows = [{"from": [random.uniform(10, 90), random.uniform(15, 85)],
              "to": random.choice(nodes)["label"], "value": random.randint(20, 700)}
             for _ in range(random.randint(3, 8))]
    return {"nodes": nodes, "flows": flows, "inflow_unit": "bn",
            "sources": [{"label": "Source region", "x": 50, "y": 85}]}


def c24():
    n = random.randint(2, 6)
    cols = []
    for i in range(n):
        segs = [random.randint(5, 50) for _ in range(4)]
        cols.append({"name": f"Region {i+1}",
                     "total_growth": f"+{random.uniform(2, 9):.1f}% p.a.",
                     "segments": segs,
                     "kpi": {"size": f"${random.randint(4, 200)}T",
                             "cagr": f"+{random.uniform(2, 8):.1f}% p.a."}})
    return {"columns": cols}


def c25():
    tree = {"nodes": [
        {"id": "root", "label": "Net new assets", "value": "4%", "x": 0, "y": 2},
        {"id": "a", "label": "Existing advisors", "value": "2%", "x": 1, "y": 3},
        {"id": "b", "label": "New advisors", "value": "2%", "x": 1, "y": 1}],
        "edges": [["root", "a"], ["root", "b"]]}
    modules = [{"name": f"Module {i+1}", "levers": [
        {"id": f"{i+1}.{k+1}", "text": f"Lever {k+1} description text",
         "highlight": random.random() > 0.6} for k in range(random.randint(2, 5))]}
        for i in range(random.randint(2, 4))]
    return {"tree": tree, "modules": modules}


def c26():
    n = random.randint(2, 6)
    regions = []
    for i in range(n):
        txn = [random.randint(50, 800) for _ in range(3)]
        non = [random.randint(20, 500) for _ in range(3)]
        regions.append({"name": f"Region {i+1}", "txn": txn, "non": non,
                        "growth": [random.randint(2, 15), random.randint(2, 10)],
                        "cagr": [[random.randint(2, 15), random.randint(2, 15)],
                                 [random.randint(2, 12), random.randint(2, 12)]]})
    return {"years": ["2019", "2025", "2030"],
            "periods": ["2019-2025", "2025-2030"], "regions": regions}


def c27():
    n = random.randint(3, 10)
    series = []
    for i in range(n):
        tsr = random.randint(-15, 90)
        vals = [100]
        for _ in range(4):
            vals.append(round(vals[-1] * (1 + tsr / 100) * random.uniform(0.85, 1.15)))
        series.append({"name": f"Sector {i+1}", "values": vals, "annual_tsr": tsr})
    return {"base_label": "INDEX: BASE = 100",
            "periods": ["2022", "2023", "2024", "2025", "2026"], "series": series}


def c28():
    n = random.randint(2, 5)
    return {"rows": [{"name": f"Battleground {i+1}",
                      "stat": f"~{random.randint(20, 90)}%",
                      "why": "Why this matters now, with a supporting survey statistic.",
                      "prove": "What providers have to prove to win here."}
                     for i in range(n)]}


def c29():
    n = random.randint(4, 10)
    rows = [{"label": f"Market {i+1}",
             "group": "Developed" if i < n // 2 else "Developing",
             "left": random.randint(2, 40), "right": random.randint(20, 80)}
            for i in range(n)]
    return {"rows": rows, "left_label": "DISAGREE", "right_label": "AGREE",
            "summary": [{"label": "Developed", "value": f"{random.randint(20,60)}%", "color": "#D82216"},
                        {"label": "Developing", "value": f"{random.randint(10,40)}%", "color": "#F48067"}]}


def c30():
    n = random.randint(3, 9)
    np_ = random.randint(2, 3)
    items = [{"label": f"Item {i+1}",
              "values": [random.randint(5, 60) for _ in range(np_)],
              "highlight": random.random() > 0.7,
              "growth": f"+{random.randint(10,60)}%" if random.random() > 0.6 else None}
             for i in range(n)]
    return {"periods": [f"P{j+1}" for j in range(np_)], "items": items,
            "summary": [{"label": "Group A", "value": f"{random.randint(50,90)}%", "color": "#D82216"},
                        {"label": "Group B", "value": f"{random.randint(40,80)}%", "color": "#F48067"}]}


def c31():
    nr = random.randint(4, 16)
    nc = random.randint(3, 9)
    return {"row_labels": [f"Category {i+1}" for i in range(nr)],
            "cols": [{"label": f"Mkt {j+1}", "group": "A" if j < nc // 2 else "B"}
                     for j in range(nc)],
            "matrix": [[random.randint(0, 1) for _ in range(nc)] for _ in range(nr)]}


def c32():
    nr = random.randint(2, 5)
    nc = random.randint(3, 11)
    base = [random.randint(40, 80) for _ in range(nc)]
    factors = [1.0, 0.5, 0.2, 0.08, 0.04]
    values = [[max(2, int(b * factors[i])) for b in base] for i in range(nr)]
    return {"row_labels": [f"Stage {i+1}" for i in range(nr)],
            "col_labels": [f"Cat {j+1}" for j in range(nc)], "values": values}


def c33():
    n = random.randint(3, 7)
    return {"unit": "x", "items": [
        {"label": f"Metric {i+1}", "multiple": round(random.uniform(1.1, 4.0), 1)}
        for i in range(n)]}


def c34():
    core = [random.randint(3, 15) for _ in range(random.randint(4, 9))]
    sup = [random.randint(2, 13) for _ in range(random.randint(3, 6))]
    return {"groups": [
        {"name": "Core", "total": sum(core), "color": "#197A56",
         "segments": [{"label": f"Func {i+1}", "value": v} for i, v in enumerate(core)]},
        {"name": "Support", "total": sum(sup), "color": "#C4B5A4",
         "segments": [{"label": f"Sup {i+1}", "value": v} for i, v in enumerate(sup)]}],
        "changes": [{"label": "Core", "delta": random.randint(-8, 8)},
                    {"label": "Support", "delta": random.randint(-8, 8)}]}


def c35():
    n = random.randint(3, 8)
    inds = ["Tech", "Insurance", "Consumer", "Energy", "Industrial", "Travel"]
    return {"rows": [
        {"industry": random.choice(inds), "workflow": f"Workflow {i+1} description",
         "ai_type": {"predictive": random.randint(40, 90), "genai": random.randint(10, 60)},
         "adoption": random.randint(15, 55),
         "impact_current": random.randint(10, 25),
         "impact_expected": random.randint(26, 45),
         "kpi": random.choice(["Revenue gains", "Cost savings", "Customer experience"])}
        for i in range(n)]}


def c36():
    stages = ["Not adopted", "Planned", "Pilot", "Scaling", "Fully deployed"]
    return {"stages": stages, "series": [
        {"name": "Future-built", "values": [random.randint(1, 10), random.randint(5, 15),
                                            random.randint(20, 35), random.randint(30, 50), random.randint(10, 25)],
         "color": "#21BF61", "deployed_total": f"{random.randint(50,70)}%"},
        {"name": "Laggards", "values": [random.randint(15, 30), random.randint(25, 40),
                                        random.randint(20, 35), random.randint(5, 15), random.randint(0, 5)],
         "color": "#C4B5A4", "deployed_total": f"{random.randint(5,20)}%"}]}


def c37():
    n = random.randint(5, 15)
    return {"iceberg": [
        {"label": "Algorithms", "pct": 10, "zone": "above"},
        {"label": "Technology", "pct": 20, "zone": "above"},
        {"label": "People & processes", "pct": 70, "zone": "below"}],
        "challenges": [{"label": f"Challenge {i+1}", "value": random.randint(40, 80),
                        "highlight": random.random() > 0.5} for i in range(n)]}


def c38():
    return {'panels': [{'name': 'Synthetic panel', 'columns': [
        {'label': f'Market {i+1}', 'total': random.randint(50, 1000),
         'growth': random.uniform(-10, 20), 'segments': [
             {'label': label, 'value': random.randint(1, 80), 'color': color}
             for label, color in [('A', '#197A56'), ('B', '#21BF61'), ('C', '#A8F0B8')]]}
        for i in range(random.randint(2, 6))]}]}


def c39():
    return {'panels': [{'title': f'Synthetic panel {i+1}',
                        'categories': ['A', 'B', 'C'],
                        'bars': [random.randint(20, 150) for _ in range(3)],
                        'bubbles': [random.randint(10, 90) for _ in range(3)],
                        'changes': ['+3%', '-2%']}
                       for i in range(random.randint(1, 3))]}


def c40():
    return {'series': [{'name': 'A', 'color': '#197A56'}, {'name': 'B', 'color': '#21BF61'}],
            'rows': [{'label': f'Synthetic item {i+1}', 'group': 'Group '+str(i//3+1),
                      'values': {name: random.randint(0, 100) if random.random()>.15 else None for name in ['A', 'B']}}
                     for i in range(random.randint(3, 10))]}


GENERATORS = {f"c{i:02d}": fn for i, fn in enumerate(
    [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10,
     c11, c12, c13, c14, c15, c16, c17, c18, c19, c20,
     c21, c22, c23, c24, c25, c26, c27, c28, c29, c30,
     c31, c32, c33, c34, c35, c36, c37, c38, c39, c40], start=1)}
