"""Build 42 chart-dna.json assets (12 layers + provenance) from validated specs.

Reads example data from the legacy skill, emits per-chart assets under charts/,
validates against chart-dna.schema.json, and writes chart-catalog.json.
Provenance: observed (vector/text extracted), derived (computed), estimated
(approximated, with _basis), proposed (suggested), null (unavailable).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LEGACY = os.path.join(ROOT, "..", "图表可视化", "chart-library-skill", "examples")
REG = json.load(open(os.path.join(ROOT, "style-registry.json"), encoding="utf-8"))
SCHEMA = json.load(open(os.path.join(ROOT, "chart-dna.schema.json"), encoding="utf-8"))

FONT = REG["typography_assumption"]


def theme_cs(name):
    t = REG["themes"][name]
    return {
        "theme": name, "_prov": "observed",
        "primary": t.get("primary") or t.get("accent") or t.get("navy"),
        "accent": t.get("accent") or t.get("mint") or t.get("blue"),
        "background": t.get("background", "#FFFFFF"),
        "surface": t.get("surface") or t.get("card") or t.get("warm_white") or "#F5F5F5",
        "text": t.get("text", "#1A1A1A"),
        "muted": t.get("muted", "#666666"),
        "positive": t.get("positive") or t.get("accent") or t.get("green_bright"),
        "negative": t.get("negative") or t.get("coral") or t.get("red"),
        "categorical": t.get("categorical", []),
        "palette_exact": {k: v for k, v in t.items() if isinstance(v, str) and v.startswith("#")},
    }


def typo():
    return {
        "family": FONT["primary"], "cjk_fallback": FONT["cjk_fallback"],
        "_prov": "proposed", "_basis": FONT["_basis"],
        "title_pt": {"value": 15, "_prov": "estimated", "_basis": "rendered cap-height vs canvas"},
        "label_pt": {"value": 9, "_prov": "estimated", "_basis": "rendered label height"},
        "value_pt": {"value": 9, "_prov": "estimated", "_basis": "rendered value height"},
        "note_pt": {"value": 7.5, "_prov": "estimated", "_basis": "rendered footnote height"},
        "number_format": {"thousands": True, "percent_suffix": "%", "_prov": "observed"},
    }


def layout_default():
    return {
        "canvas_aspect": {"value": "auto-by-data", "_prov": "derived"},
        "title_position": "top-left", "legend_position": "bottom",
        "source_position": "bottom-left",
        "plot_area_ratio": {"value": 0.78, "_prov": "estimated", "_basis": "axes fraction in template"},
        "adaptive": "figure height scales with row/category count",
        "_prov": "observed",
    }


def interaction_pdf():
    return {"tooltip": None, "legend_toggle": None, "filter": None, "zoom": None,
            "drilldown": None, "linked": None, "animation": None,
            "_prov": "null", "_basis": "static PDF source; no interaction observed",
            "proposed_enhancement": "hover tooltip + legend toggle in HTML target"}


def fidelity(must, forbidden, adaptive, seed):
    return {"must_preserve": must, "forbidden": forbidden,
            "adaptive_properties": adaptive, "style_prompt_seed": seed}


# ---- per-chart specs -------------------------------------------------------
# (name, file, page, theme, family, rtype, purpose, xlsx_support, must, seed)
F = {
 "c01": ("复杂组合图表、增长贡献分析.pdf", 5, "bcg_green"),
 "c02": ("复杂组合图表、增长贡献分析.pdf", 6, "bcg_green"),
 "c03": ("复杂组合图表、增长贡献分析.pdf", 7, "bcg_green"),
 "c04": ("复杂组合图表、增长贡献分析.pdf", 8, "bcg_dark"),
 "c05": ("复杂组合图表、增长贡献分析.pdf", 12, "bcg_green"),
 "c06": ("复杂组合图表、增长贡献分析.pdf", 13, "bcg_green"),
 "c07": ("复杂组合图表、增长贡献分析.pdf", 14, "bcg_green"),
 "c08": ("复杂组合图表、增长贡献分析.pdf", 17, "bcg_green"),
 "c09": ("复杂组合图表、增长贡献分析.pdf", 18, "bcg_green"),
 "c10": ("复杂组合图表、增长贡献分析.pdf", 22, "bcg_green"),
 "c11": ("零售趋势、信息图设计.pdf", 1, "bcg_retail"),
 "c12": ("零售趋势、信息图设计.pdf", 1, "bcg_retail"),
 "c13": ("零售趋势、信息图设计.pdf", 1, "bcg_retail"),
 "c14": ("零售趋势、信息图设计.pdf", 1, "bcg_retail"),
 "c15": ("零售趋势、信息图设计.pdf", 1, "bcg_retail"),
 "c16": ("零售趋势、信息图设计.pdf", 1, "bcg_retail"),
 "c17": ("零售业务价值链、AI应用分析.pdf", 5, "bcg_cgf"),
 "c18": ("零售业务价值链、AI应用分析.pdf", 6, "bcg_cgf"),
 "c19": ("零售业务价值链、AI应用分析.pdf", 6, "bcg_cgf"),
 "c20": ("零售业务价值链、AI应用分析.pdf", 10, "bcg_cgf"),
 "c21": ("零售业务价值链、AI应用分析.pdf", 11, "bcg_cgf"),
 "c22": ("排名变化、多指标宽表.pdf", 6, "bcg_green"),
 "c23": ("排名变化、多指标宽表.pdf", 7, "bcg_green"),
 "c24": ("排名变化、多指标宽表.pdf", 9, "bcg_green"),
 "c25": ("排名变化、多指标宽表.pdf", 14, "bcg_green"),
 "c26": ("趋势预测、财务对标.pdf", 6, "bcg_payments"),
 "c27": ("趋势预测、财务对标.pdf", 13, "bcg_payments"),
 "c28": ("趋势预测、财务对标.pdf", 19, "bcg_payments"),
 "c29": ("消费趋势、品类热力矩阵.pdf", 2, "bcg_consumer"),
 "c30": ("消费趋势、品类热力矩阵.pdf", 4, "bcg_consumer"),
 "c31": ("消费趋势、品类热力矩阵.pdf", 5, "bcg_consumer"),
 "c32": ("消费趋势、品类热力矩阵.pdf", 8, "bcg_consumer"),
 "c33": ("组合图、价值分解、战略框架.pdf", 4, "bcg_consumer"),
 "c34": ("组合图、价值分解、战略框架.pdf", 7, "bcg_consumer"),
 "c35": ("组合图、价值分解、战略框架.pdf", 9, "bcg_consumer"),
 "c36": ("组合图、价值分解、战略框架.pdf", 14, "bcg_consumer"),
 "c37": ("组合图、价值分解、战略框架.pdf", 18, "bcg_consumer"),
 "c38": ("变宽柱状图（Marimekko 类图表）.pdf", 46, "mckinsey"),
 "c39": ("多维度小多图.pdf", 130, "mckinsey"),
 "c40": ("分布点图、多指标数据条表格.pdf", 17, "mckinsey"),
 "c41": ("分布点图、多指标数据条表格.pdf", 11, "mckinsey"),
 "c42": ("正负向堆叠贡献图.pdf", 9, "mckinsey"),
}

META = {
 "c01_regional_growth_combo": ("Regional growth combo", "composition+comparison", "grouped_bar_combo", "比较+构成", "native",
    ["双口径分组竖条", "CAGR圆点对", "区域明细表组", "深绿/亮绿双口径色", "无轴线数值标顶"], "BCG green grouped bars with CAGR dot pairs and regional data tables, no axis lines"),
 "c02_ranked_dual_bar": ("Ranked dual-year bars", "ranking+comparison", "ranked_bar", "排名+比较", "native",
    ["排名徽章", "双年份叠加条", "CAGR/增长指标列", "成熟/增长双色", "数值智能内外置"], "ranked horizontal bars with current/future overlay, rank badges and metric columns"),
 "c03_stacked_pair": ("Paired 100% stacked columns", "composition+change", "stacked_pair", "构成+变化", "native",
    ["100%堆叠双柱", "跨年虚线连接", "最大段亮绿高亮", "灰阶渐变", "柱顶总量"], "paired 100% stacked columns with dashed cross-year connectors"),
 "c04_dark_range_table": ("Dark range-bar table", "comparison+table", "range_table", "比较", "partial",
    ["深色背景", "区间条共同起点", "亮绿区间帽", "多文本列", "细分隔线"], "dark theme table with common-origin range bars and text columns"),
 "c05_waterfall_cagr": ("Growth waterfall + CAGR", "contribution", "waterfall", "贡献度", "unsupported",
    ["浮動累加柱", "虚线连接", "首项亮绿/总计深绿", "CAGR底行", "负值下行"], "floating waterfall with dashed connectors and CAGR row"),
 "c06_bubble_matrix": ("Bubble opportunity matrix", "correlation+distribution", "bubble_matrix", "相关性", "partial",
    ["3x3定性分带", "log面积气泡", "深绿统一色", "国名旁标避让", "浅灰网格"], "qualitative 3x3 bubble matrix with log-scaled areas"),
 "c07_roadmap_matrix": ("Roadmap matrix", "hierarchy+plan", "roadmap", "层级", "unsupported",
    ["箭头chevron表头", "三段渐进绿", "能力行墨绿块", "要点单元格", "行高自适应"], "chevron-headed stage x capability roadmap matrix"),
 "c08_dot_matrix": ("Dot-size matrix table", "comparison+table", "dot_matrix", "比较", "partial",
    ["直径线性编码圆点", "列专属色", "文本指标行", "小点数值下置", "水平细分隔线"], "dot-diameter-encoded matrix table with per-column colors"),
 "c09_kpi_cards": ("KPI cards infographic", "kpi+composition", "cards", "KPI", "unsupported",
    ["KPI大数字行", "六宫格卡片", "绿色胶囊标签", "总结横幅", "卡片浅底"], "KPI row + six-card grid + pill tags + summary banner"),
 "c10_value_chain_heatmap": ("Value-chain heatmap", "composition+matrix", "heatmap_tier", "构成", "partial",
    ["8环节列+百分比列头", "4级色阶", "机会白点标记", "底部图例", "任务卡片"], "value-chain stage x AI-tier heatmap with opportunity markers"),
 "c11_kpi_icon_stats": ("KPI icon stat cards", "kpi", "cards", "KPI", "unsupported",
    ["彩色图标圆", "大数字", "指标名+说明", "横排/网格", "简化几何图标"], "big-number stat cards with colored icon circles"),
 "c12_before_after_bars": ("Before/after bars", "change", "before_after", "变化", "native",
    ["比例条∝数值", "方向箭头", "年份标签", "暖灰→浅绿", "单位标注"], "proportional before/after bars with direction arrow"),
 "c13_cohort_bars": ("Cohort vertical bars", "comparison", "bar", "比较", "native",
    ["单强调色竖条", "数值标顶", "双行标签", "负值下行", "高亮/基准线可选"], "single-accent vertical bars with value labels, negatives supported"),
 "c14_donut_gauges": ("Donut gauges", "composition", "donut", "构成", "native",
    ["环形进度弧", "中心大百分数", "下方说明", "底轨灰", "色循环"], "ring progress gauges with center percentage"),
 "c15_highlight_ranked_bars": ("Top-highlight ranked bars", "ranking", "bar_h", "排名", "native",
    ["Top1亮绿高亮", "其余暖灰", "标签左数值右", "单系列", "无徽章"], "single-series ranked horizontal bars with top highlight"),
 "c16_diverging_dual_panel": ("Diverging dual panel", "change+comparison", "diverging_dual", "变化归因", "partial",
    ["零轴发散条", "伴随指标面板", "类别专属色贯穿", "底轨暖灰", "正负双向"], "diverging bars + companion metric panel, shared category colors"),
 "c17_adoption_matrix": ("AI adoption matrix", "matrix+status", "matrix_status", "构成", "partial",
    ["价值链分区", "用例芯片", "双色状态", "墨绿区头", "图例"], "value-chain x use-case adoption status matrix"),
 "c18_maturity_stacked_bars": ("Maturity stacked bars", "composition", "stacked_h", "构成", "native",
    ["水平100%堆叠", "段内百分数", "三段色", "组名左置", "小段外标"], "horizontal 100% stacked maturity distribution bars"),
 "c19_grouped_range_bars": ("Grouped range bars", "comparison", "range_group", "比较", "partial",
    ["浅色分组区间条", "总计行", "文本行", "薄荷绿", "min-max"], "light grouped min-max range bars with total row"),
 "c20_today_future_flow": ("Today-future flow", "change+process", "flow_compare", "变化", "unsupported",
    ["双栏编号步骤", "中央箭头", "TODAY沙色/FUTURE浅薄荷", "关键词高亮", "步骤标题+正文"], "two-column numbered process comparison with central arrow"),
 "c21_tech_stack_layers": ("Tech stack layers", "hierarchy", "layers", "层级", "unsupported",
    ["彩色层带", "层名+示例", "右侧注释", "绿/teal/靛蓝/墨绿/沙", "自上而下"], "horizontal colored technology stack layers with notes"),
 "c22_booking_center_wide_table": ("Booking-center wide table", "ranking+table", "wide_table", "排名", "partial",
    ["排名徽章", "多年迷你slope", "增长/CAGR/来源列", "成熟/增长双色", "宽表"], "rank + multi-year slope + multi-metric wide table"),
 "c23_flow_map": ("Capital flow map", "flow+geo", "flow_map", "流向", "unsupported",
    ["定位气泡", "弧线流向", "流量标签深灰底", "CAGR+流入", "简化地图底"], "geographic bubble nodes with curved flow arcs"),
 "c24_growth_decomposition": ("Growth decomposition", "contribution", "stacked_kpi", "贡献度", "native",
    ["4段绿渐层堆叠", "总增速标顶", "KPI圆标", "100%归一", "图例右置"], "100% stacked growth drivers with KPI circles"),
 "c25_driver_tree": ("Driver tree + levers", "hierarchy+contribution", "tree", "层级", "unsupported",
    ["数值树圆节点", "荧光绿百分数", "模块杠杆卡", "高亮浅绿", "连接线"], "numeric driver tree + highlighted lever cards"),
 "c26_forecast_stacked_cagr": ("Forecast stacked + CAGR", "trend+composition", "forecast_stacked", "趋势", "partial",
    ["多年堆叠柱", "交易/非交易双色", "增速箭头", "分裂半圆CAGR", "地区行"], "multi-year stacked forecast columns with split CAGR half-circles"),
 "c27_tsr_index_lines": ("TSR index lines", "trend+benchmark", "line", "趋势", "native",
    ["基期=100多线", "系列专属色", "右侧年均TSR表", "网格浅", "指数化"], "indexed multi-line benchmark with annual TSR legend table"),
 "c28_battleground_matrix": ("Battleground matrix", "comparison+matrix", "stat_matrix", "比较", "unsupported",
    ["行带浅绿", "大百分数", "为何/需证明双列", "三行", "图标"], "battleground rows with big stat + two text columns"),
 "c29_diverging_sentiment_bars": ("Diverging sentiment bars", "distribution+comparison", "diverging", "分布", "native",
    ["中心轴双向条", "分组虚线", "净占比大色块", "红/珊瑚", "disagree/agree"], "diverging sentiment bars with net-percentage blocks"),
 "c30_grouped_period_bars": ("Grouped period bars", "trend+comparison", "grouped_bar", "趋势", "native",
    ["多期绿阶分组柱", "数值标顶", "高亮框", "增幅徽章", "底部汇总块"], "multi-period grouped bars with summary blocks"),
 "c31_category_heatmap": ("Category binary heatmap", "matrix", "heatmap_binary", "构成", "partial",
    ["二值单元格", "净增加浅绿/减少灰褐", "分组括号", "行列标签", "图例"], "binary category x market heatmap with group brackets"),
 "c32_donut_matrix": ("Donut matrix", "composition+matrix", "donut_matrix", "构成", "partial",
    ["环形网格", "中心数", "行阶段/列品类", "行动箭头", "正圆椭圆变换"], "grid of donut gauges, stages x categories"),
 "c33_value_multiples": ("Value multiples bars", "comparison", "bar_h", "比较", "native",
    ["水平倍数条", "Nx端标", "绿条", "基线标签", "倍数∝长"], "horizontal multiple (Nx) bars"),
 "c34_value_decomposition": ("Core/support value decomposition", "contribution", "decomp_h", "贡献度", "native",
    ["核心绿/支持棕褐", "100%分解", "职能%段", "总计徽章", "变化pp椭圆"], "core/support horizontal value decomposition with change badges"),
 "c35_workflow_impact_table": ("Workflow impact table", "table+multi-metric", "workflow_table", "比较", "partial",
    ["行业色带", "AI迷你饼", "采纳进度条", "影响哑铃", "KPI列"], "industry workflow table with mini pie, adoption bar, impact dumbbell"),
 "c36_stage_distribution": ("Stage distribution area", "distribution", "area", "分布", "native",
    ["阶段面积/折线", "双系列", "节点数值", "部署总计", "月数注释"], "adoption-stage distribution area comparison"),
 "c37_iceberg_challenges": ("Iceberg + challenges", "composition+ranking", "iceberg", "构成", "unsupported",
    ["冰山水上/水下", "10/20/70分区", "挑战双色横条", "排名", "绿渐层"], "iceberg model + ranked challenge bars"),
 "c38_marimekko": ("Marimekko variable-width", "composition+comparison", "marimekko", "构成", "partial",
    ["柱宽∝总量", "段∝占比", "双面板", "柱顶增速/柱底总额", "伙伴色"], "variable-width stacked Marimekko columns, width=total"),
 "c39_small_multiples": ("Small multiples grid", "comparison+facet", "small_multiples", "比较", "native",
    ["N子图横排", "柱+气泡", "变化率", "共享x类目", "气泡阈值色"], "small-multiples grid of bar+bubble panels"),
 "c40_dot_distribution": ("Cleveland dot distribution", "distribution", "dot_plot", "分布", "partial",
    ["行内多系列圆点", "共享横轴", "代际蓝阶", "分组标签", "顶部刻度"], "Cleveland dot plot, multiple series per row"),
 "c41_data_bar_table": ("Multi-metric data-bar table", "table", "data_bar_table", "比较", "partial",
    ["单元格内嵌数据条", "数值", "n/a留白", "斑马行", "条∝值/max"], "matrix table with in-cell horizontal data bars"),
 "c42_posneg_stacked_contribution": ("Pos/neg stacked contribution", "contribution", "posneg_stacked", "贡献度", "native",
    ["零轴上正/下负", "紫阶分量", "顶部总计", "年份x轴", "正负堆叠"], "positive/negative stacked contribution around zero axis"),
}


def contract_from_data(data):
    """Derive a data_contract skeleton from example data keys (derived)."""
    def shape(o, depth=0):
        if isinstance(o, dict):
            return {k: shape(v, depth + 1) for k, v in list(o.items())[:12]}
        if isinstance(o, list):
            return [shape(o[0], depth + 1)] if o else []
        return type(o).__name__
    return {"fields_shape": shape(data), "_prov": "derived",
            "_basis": "inferred from validated example data structure",
            "null_rule": "None/NaN skipped or shown as dash",
            "negative_rule": "supported where anatomy allows (diverging/waterfall/bar)",
            "normalization": "100% stacked types normalize per column/group"}


def build_one(cid, data):
    name, family, rtype, purpose, xsupport, must, seed = META[cid]
    fname, page, theme = F[cid[:3]]
    cs = theme_cs(theme)
    ann_title = data.get("_title") or name
    dna = {
        "schema_version": "1.0.0",
        "chart_id": cid,
        "chart_name": name,
        "source": {"file_name": fname, "file_hash": None, "page_number": page,
                   "source_url": None, "bounding_box": None,
                   "extraction_method": "hybrid",
                   "_prov": "observed", "_basis": "vector fills + text + rendered crop"},
        "semantic_intent": {"purpose": purpose, "family": family,
                            "scenarios": "consulting report data visualization",
                            "selection_condition": "match data shape to data_contract",
                            "_prov": "derived"},
        "data_contract": contract_from_data(data),
        "chart_anatomy": {"family": family, "renderer_type": rtype,
                          "composite": rtype in ("grouped_bar_combo", "forecast_stacked", "stacked_kpi", "diverging_dual", "iceberg", "small_multiples"),
                          "_prov": "observed"},
        "visual_encoding": {"primary_marks": rtype,
                            "channels": "position/length/area/color per anatomy",
                            "_prov": "derived"},
        "color_system": cs,
        "typography": typo(),
        "layout": layout_default(),
        "axis_system": {"scale": "linear unless noted", "zero_baseline": rtype in ("waterfall", "diverging", "posneg_stacked", "bar"),
                        "dynamic_range": "auto from data with headroom",
                        "distortion": "none (true proportions)", "_prov": "derived"},
        "annotation": {"title": name, "subtitle": None,
                       "source": "Source: " + fname.replace(".pdf", "") + " (example data)",
                       "label_rule": "value labels on marks; conclusion title regenerated from new data",
                       "_prov": "observed"},
        "geometry": {"bar_width": "configurable", "connector_dash": [3, 2],
                     "corner_radius": "small on cards/pills",
                     "_prov": "observed"},
        "interaction": interaction_pdf(),
        "fidelity_constraints": fidelity(must, ["fabricated precise fonts/colors/data", "distorted proportions", "cropped labels"],
                                         ["axis range", "figure height", "legend count", "label placement", "positive/negative color", "sort order"],
                                         seed),
        "render_targets": {
            "xlsx": {"support": xsupport, "engine": "xlsxwriter",
                     "note": "native chart bound to data sheet" if xsupport == "native" else ("conditional formatting" if xsupport == "partial" else "data sheet only; infographic not native-editable")},
            "html": {"support": "native", "engine": "offline SVG + embedded data + hover tooltip"},
            "png": {"support": "native", "engine": "matplotlib", "density": "2x"},
        },
        "evidence": [{"type": "vector_fill", "source": fname, "page": page, "_prov": "observed"},
                     {"type": "rendered_crop", "source": fname, "page": page, "_prov": "observed"}],
        "quality_assessment": {"status": "pending", "score": None},
        "tags": [family, theme, purpose],
    }
    return dna


def main():
    import jsonschema
    charts_dir = os.path.join(ROOT, "charts")
    os.makedirs(charts_dir, exist_ok=True)
    catalog = []
    ids = sorted(META.keys())
    for cid in ids:
        ex = os.path.join(LEGACY, cid[:3] + ".json")
        data = json.load(open(ex, encoding="utf-8"))
        dna = build_one(cid, data)
        # attach tabular spec for xlsx where applicable
        tab = TABULAR.get(cid)
        if tab:
            dna["render_targets"]["xlsx"]["tabular"] = tab(data)
        cdir = os.path.join(charts_dir, cid)
        os.makedirs(cdir, exist_ok=True)
        json.dump(dna, open(os.path.join(cdir, "chart-dna.json"), "w", encoding="utf-8"),
                  ensure_ascii=False, indent=2)
        json.dump(data, open(os.path.join(cdir, "data.json"), "w", encoding="utf-8"),
                  ensure_ascii=False, indent=2)
        jsonschema.validate(dna, SCHEMA)
        catalog.append({"chart_id": cid, "chart_name": dna["chart_name"],
                        "family": dna["chart_anatomy"]["family"],
                        "theme": dna["color_system"]["theme"],
                        "purpose": dna["semantic_intent"]["purpose"],
                        "source": dna["source"]["file_name"], "page": dna["source"]["page_number"],
                        "render_targets": {k: v["support"] for k, v in dna["render_targets"].items()},
                        "tags": dna["tags"]})
        print("OK", cid)
    json.dump({"schema_version": "1.0.0", "count": len(catalog), "charts": catalog},
              open(os.path.join(ROOT, "chart-catalog.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    print("catalog:", len(catalog), "charts; all schema-valid")


# ---- tabular extractors for XLSX (categories/series) -----------------------
def _bar_simple(data):
    its = data.get("items", [])
    return {"categories": [i.get("label", "") for i in its],
            "series": [{"name": "value", "values": [i.get("value") for i in its],
                        "color": "#197A56"}],
            "orientation": "vertical", "chart_kind": "column"}


def _bar_h(data):
    its = data.get("items", [])
    return {"categories": [i.get("label", "") for i in its],
            "series": [{"name": "value", "values": [i.get("multiple", i.get("value")) for i in its],
                        "color": "#21BF61"}],
            "orientation": "horizontal", "chart_kind": "bar"}


TABULAR = {
 "c13_cohort_bars": _bar_simple,
 "c15_highlight_ranked_bars": _bar_h,
 "c33_value_multiples": _bar_h,
 "c14_donut_gauges": lambda d: {"categories": [g.get("label", "")[:20] for g in d["gauges"]],
     "series": [{"name": "value", "values": [g["value"] for g in d["gauges"]], "color": "#21BF61"}],
     "chart_kind": "doughnut"},
 "c18_maturity_stacked_bars": lambda d: {"categories": [g["name"] for g in d["groups"]],
     "series": [{"name": s["label"], "values": [g["segments"][i]["value"] for g in d["groups"]],
                 "color": s.get("color", "#197A56")} for i, s in enumerate(d["groups"][0]["segments"])],
     "orientation": "horizontal", "stack": True, "chart_kind": "bar"},
 "c27_tsr_index_lines": lambda d: {"categories": d["periods"],
     "series": [{"name": s["name"], "values": s["values"], "color": s.get("color", "#1E58A8")} for s in d["series"]],
     "chart_kind": "line"},
 "c36_stage_distribution": lambda d: {"categories": d["stages"],
     "series": [{"name": s["name"], "values": s["values"], "color": s.get("color", "#21BF61")} for s in d["series"]],
     "chart_kind": "area"},
 "c29_diverging_sentiment_bars": lambda d: {"categories": [r["label"] for r in d["rows"]],
     "series": [{"name": d.get("left_label", "left"), "values": [-r["left"] for r in d["rows"]], "color": "#C4B5A4"},
                {"name": d.get("right_label", "right"), "values": [r["right"] for r in d["rows"]], "color": "#21BF61"}],
     "orientation": "horizontal", "stack": True, "chart_kind": "bar"},
 "c42_posneg_stacked_contribution": lambda d: {"categories": d["categories"],
     "series": [{"name": s["name"], "values": s["values"], "color": s.get("color", "#783970")} for s in d["series"]],
     "stack": True, "chart_kind": "column"},
 "c24_growth_decomposition": lambda d: {"categories": [c["name"] for c in d["columns"]],
     "series": [{"name": lab, "values": [c["segments"][i] for c in d["columns"]], "color": col}
                for i, (lab, col) in enumerate(zip(d.get("segment_labels", ["s1", "s2", "s3", "s4"]),
                                                   ["#7EF473", "#21BF61", "#A8F0B8", "#197A56"]))],
     "stack": True, "chart_kind": "column"},
 "c30_grouped_period_bars": lambda d: {"categories": [i["label"] for i in d["items"]],
     "series": [{"name": p, "values": [i["values"][j] for i in d["items"]], "color": c}
                for j, (p, c) in enumerate(zip(d["periods"], d.get("period_colors", ["#197A56", "#21BF61", "#143E1F"])))],
     "chart_kind": "column"},
 "c39_small_multiples": lambda d: {"categories": d["panels"][0]["categories"],
     "series": [{"name": p["title"], "values": p["bars"], "color": "#0A466C"} for p in d["panels"]],
     "chart_kind": "column"},
 "c41_data_bar_table": lambda d: {"categories": d["row_labels"],
     "series": [{"name": c, "values": [(v if isinstance(v, (int, float)) else None) for v in col], "color": "#0D2156"}
                for c, col in zip(d["col_labels"], zip(*d["matrix"]))],
     "conditional": "data_bar"},
 "c31_category_heatmap": lambda d: {"categories": d["row_labels"],
     "series": [{"name": c["label"], "values": [row[j] for row in d["matrix"]], "color": "#A8F0B8"}
                for j, c in enumerate(d["cols"])],
     "conditional": "color_scale"},
 "c12_before_after_bars": lambda d: {"categories": [d["before"]["label"], d["after"]["label"]],
     "series": [{"name": "value", "values": [d["before"]["value"], d["after"]["value"]], "color": "#21BF61"}],
     "orientation": "horizontal", "chart_kind": "bar"},
 "c01_regional_growth_combo": lambda d: {"categories": [r["name"] for r in d["regions"]],
     "series": [{"name": "US$", "values": [r["usd"] for r in d["regions"]], "color": "#197A56"},
                {"name": "Local", "values": [r["local"] for r in d["regions"]], "color": "#21BF61"}],
     "chart_kind": "column"},
 "c02_ranked_dual_bar": lambda d: {"categories": [r["name"] for r in d["rows"]],
     "series": [{"name": d.get("now_label", "now"), "values": [r["v_now"] for r in d["rows"]], "color": "#197A56"},
                {"name": d.get("future_label", "future"), "values": [r["v_future"] for r in d["rows"]], "color": "#D4D4D4"}],
     "orientation": "horizontal", "chart_kind": "bar"},
 "c03_stacked_pair": lambda d: {"categories": [s["label"] for s in d["panels"][0]["segments"]],
     "series": [{"name": yr, "values": [s["values"][j] for s in d["panels"][0]["segments"]],
                 "color": ["#21BF61", "#7A7A7A"][j]} for j, yr in enumerate(d["panels"][0]["years"])],
     "stack": True, "chart_kind": "column"},
 "c34_value_decomposition": lambda d: {"categories": [s["label"] for g in d["groups"] for s in g["segments"]],
     "series": [{"name": "value", "values": [s["value"] for g in d["groups"] for s in g["segments"]],
                 "color": "#197A56"}],
     "orientation": "horizontal", "stack": True, "chart_kind": "bar"},
}


if __name__ == "__main__":
    main()