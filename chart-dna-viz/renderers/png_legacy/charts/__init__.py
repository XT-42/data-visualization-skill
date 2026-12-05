"""Chart registry.

Usage:
    from charts import render_chart, list_charts
    fig = render_chart("c05_waterfall_cagr", data, title="...")
    fig.savefig("out.png")

Or import a module directly:
    from charts import c05_waterfall_cagr as wf
    fig = wf.render(data)
"""
from . import (c01_regional_growth_combo, c02_ranked_dual_bar,
               c03_stacked_pair, c04_dark_range_table, c05_waterfall_cagr,
               c06_bubble_matrix, c07_roadmap_matrix, c08_dot_matrix,
               c09_kpi_cards, c10_value_chain_heatmap,
               c11_kpi_icon_stats, c12_before_after_bars, c13_cohort_bars,
               c14_donut_gauges, c15_highlight_ranked_bars,
               c16_diverging_dual_panel,
               c17_adoption_matrix, c18_maturity_stacked_bars,
               c19_grouped_range_bars, c20_today_future_flow,
               c21_tech_stack_layers, c22_booking_center_wide_table,
               c23_flow_map, c24_growth_decomposition, c25_driver_tree,
               c26_forecast_stacked_cagr, c27_tsr_index_lines,
               c28_battleground_matrix,
               c29_diverging_sentiment_bars, c30_grouped_period_bars,
               c31_category_heatmap, c32_donut_matrix, c33_value_multiples,
               c34_value_decomposition, c35_workflow_impact_table,
               c36_stage_distribution, c37_iceberg_challenges,
               c38_marimekko, c39_small_multiples, c40_dot_distribution,
               c41_data_bar_table, c42_posneg_stacked_contribution)

CHARTS = {
    "c01_regional_growth_combo": c01_regional_growth_combo,
    "c02_ranked_dual_bar": c02_ranked_dual_bar,
    "c03_stacked_pair": c03_stacked_pair,
    "c04_dark_range_table": c04_dark_range_table,
    "c05_waterfall_cagr": c05_waterfall_cagr,
    "c06_bubble_matrix": c06_bubble_matrix,
    "c07_roadmap_matrix": c07_roadmap_matrix,
    "c08_dot_matrix": c08_dot_matrix,
    "c09_kpi_cards": c09_kpi_cards,
    "c10_value_chain_heatmap": c10_value_chain_heatmap,
    "c11_kpi_icon_stats": c11_kpi_icon_stats,
    "c12_before_after_bars": c12_before_after_bars,
    "c13_cohort_bars": c13_cohort_bars,
    "c14_donut_gauges": c14_donut_gauges,
    "c15_highlight_ranked_bars": c15_highlight_ranked_bars,
    "c16_diverging_dual_panel": c16_diverging_dual_panel,
    "c17_adoption_matrix": c17_adoption_matrix,
    "c18_maturity_stacked_bars": c18_maturity_stacked_bars,
    "c19_grouped_range_bars": c19_grouped_range_bars,
    "c20_today_future_flow": c20_today_future_flow,
    "c21_tech_stack_layers": c21_tech_stack_layers,
    "c22_booking_center_wide_table": c22_booking_center_wide_table,
    "c23_flow_map": c23_flow_map,
    "c24_growth_decomposition": c24_growth_decomposition,
    "c25_driver_tree": c25_driver_tree,
    "c26_forecast_stacked_cagr": c26_forecast_stacked_cagr,
    "c27_tsr_index_lines": c27_tsr_index_lines,
    "c28_battleground_matrix": c28_battleground_matrix,
    "c29_diverging_sentiment_bars": c29_diverging_sentiment_bars,
    "c30_grouped_period_bars": c30_grouped_period_bars,
    "c31_category_heatmap": c31_category_heatmap,
    "c32_donut_matrix": c32_donut_matrix,
    "c33_value_multiples": c33_value_multiples,
    "c34_value_decomposition": c34_value_decomposition,
    "c35_workflow_impact_table": c35_workflow_impact_table,
    "c36_stage_distribution": c36_stage_distribution,
    "c37_iceberg_challenges": c37_iceberg_challenges,
    "c38_marimekko": c38_marimekko,
    "c39_small_multiples": c39_small_multiples,
    "c40_dot_distribution": c40_dot_distribution,
    "c41_data_bar_table": c41_data_bar_table,
    "c42_posneg_stacked_contribution": c42_posneg_stacked_contribution,
}

# short aliases
ALIASES = {cid.split("_")[0]: cid for cid in CHARTS}


def list_charts():
    return list(CHARTS)


def get_module(chart_id):
    cid = ALIASES.get(chart_id, chart_id)
    if cid not in CHARTS:
        raise KeyError(f"unknown chart '{chart_id}'. Available: {list(CHARTS)}")
    return CHARTS[cid]


def render_chart(chart_id, data, **kwargs):
    return get_module(chart_id).render(data, **kwargs)