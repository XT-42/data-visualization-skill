"""Render all example charts to examples/output/ (PNG + SVG).

Run from the skill root:  python scripts/render_examples.py
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from charts import CHARTS
from charts._common import save

TITLES = {
    "c01_regional_growth_combo": ("Financial Wealth Rose 10.7% Globally, with Wide Variation Across Regions", "Exhibit 1"),
    "c02_ranked_dual_bar": ("The Top Ten Booking Centers Dominate Cross-Border Flows", "Exhibit 2"),
    "c03_stacked_pair": ("Hong Kong Claims the Top Spot as the World's Largest Booking Center", "Exhibit 3"),
    "c04_dark_range_table": ("Independent Wealth Managers Enjoy Rapid Rates of Growth", "Especially in Emerging Markets"),
    "c05_waterfall_cagr": ("Emerging Markets Will Add Close to $7 Trillion in Financial Wealth by 2030", "Exhibit 4"),
    "c06_bubble_matrix": ("High-Growth, Low-Maturity Markets Offer the Largest Untapped Opportunity", "Exhibit 5"),
    "c07_roadmap_matrix": ("Retail Banks Build Wealth Management Step by Step", "Exhibit 6"),
    "c08_dot_matrix": ("Top Family-Owned Businesses in Asia: Leadership Age over 70", "Exhibit 7"),
    "c09_kpi_cards": ("AI-First Wealth Managers Capture Value Across Six Dimensions", "Exhibit 9"),
    "c10_value_chain_heatmap": ("AI Is Disrupting Much of the Wealth Management Value Chain", "Exhibit 10"),
    "c11_kpi_icon_stats": ("Impact of AI and Automation on Store Operations", "Retail Predictions 01"),
    "c12_before_after_bars": ("Attackers' Breakout Time", "Retail Predictions 02"),
    "c13_cohort_bars": ("Very Uncomfortable with Personalization Using Public Data", "Retail Predictions 03"),
    "c14_donut_gauges": ("Many Users Are Using Answer Engines in Place of Search Engines", "Retail Predictions 04"),
    "c15_highlight_ranked_bars": ("Consumers Rank In-Store Experience and Events as Most Memorable", "Retail Predictions 05"),
    "c16_diverging_dual_panel": ("Value & Luxury Apparel Visits Grow; Median HHI Is Bifurcated", "Retail Predictions 06"),
    "c17_adoption_matrix": ("Where the Focus Is Today", "AI in CPG & Retail · Ex 1"),
    "c18_maturity_stacked_bars": ("Significant Dispersion in Maturity; CPG Lags Retailers", "AI in CPG & Retail · Ex 2"),
    "c19_grouped_range_bars": ("Potential Value Today", "AI in CPG & Retail · Ex 3"),
    "c20_today_future_flow": ("From Fixed to Always-on Merchandising", "AI in CPG & Retail · Ex 6"),
    "c21_tech_stack_layers": ("What Leaders Do on the Stack", "AI in CPG & Retail · Ex 7"),
    "c22_booking_center_wide_table": ("Cross-Border Wealth by Booking Centers", "Global Wealth 2025 · Ex 2"),
    "c23_flow_map": ("Major Booking Centers Will See Strong Growth Through 2029", "Global Wealth 2025 · Ex 3"),
    "c24_growth_decomposition": ("Organic Growth Accounted for Only a Quarter of AuM Gains", "Global Wealth 2025 · Ex 4"),
    "c25_driver_tree": ("Top Firms Focus on a Few High-Impact Levers", "Global Wealth 2025 · Ex 6"),
    "c26_forecast_stacked_cagr": ("Transaction Revenues Will Drive Growth", "Global Payments 2026 · Ex 1"),
    "c27_tsr_index_lines": ("Payments Trails the S&P 500 in TSR Index Score", "Global Payments 2026 · Ex 3"),
    "c28_battleground_matrix": ("Three Battlegrounds Will Determine Who Wins", "Global Payments 2026 · Ex 5"),
    "c29_diverging_sentiment_bars": ("Developed Markets Are More Pessimistic About Growth", "Consumer Radar · p2"),
    "c30_grouped_period_bars": ("Intent to Increase Spending Continues to Rise", "Consumer Radar · p4"),
    "c31_category_heatmap": ("Consumers Will Rationalize Spending to Navigate Rising Costs", "Consumer Radar · p5"),
    "c32_donut_matrix": ("Concerned About Sustainability, but Few Will Pay for It", "Consumer Radar · p8"),
    "c33_value_multiples": ("Value Achieved by Future-Built Firms", "AI Value Gap · Ex 1"),
    "c34_value_decomposition": ("70% of AI's Value Is Concentrated in Core Businesses", "AI Value Gap · Ex 3"),
    "c35_workflow_impact_table": ("Scaled Workflows in the Core Business Are Creating Value", "AI Value Gap · Ex 4"),
    "c36_stage_distribution": ("Efficient Prioritization Enables Faster Deployment", "AI Value Gap · Ex 8"),
    "c37_iceberg_challenges": ("Most AI Roadblocks Involve People, Organization & Processes", "AI Value Gap · Ex 10"),
}
SOURCE = "Source: BCG Global Wealth Report 2026 / 2026 Retail Predictions (example data); template: chart-library-skill."


def main():
    out = os.path.join(ROOT, "examples", "output")
    os.makedirs(out, exist_ok=True)
    for cid, mod in CHARTS.items():
        with open(os.path.join(ROOT, "examples", cid.split("_")[0] + ".json"),
                  encoding="utf-8") as f:
            data = json.load(f)
        title, subtitle = TITLES[cid]
        fig = mod.render(data, title=title, subtitle=subtitle, source=SOURCE)
        paths = save(fig, os.path.join(out, cid))
        print("OK", cid, "->", ", ".join(os.path.basename(p) for p in paths))


if __name__ == "__main__":
    main()