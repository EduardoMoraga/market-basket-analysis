# Market Basket Analysis: Association Rule Mining for Retail

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

<p align="center">
  <img src="outputs/figures/network_graph.png" width="700" alt="Product Association Network"/>
</p>

## Business Context

In **Trade Marketing**, understanding which products customers buy together unlocks high-impact decisions:

| Application | Business Impact |
|------------|----------------|
| **Store Layout** | Place associated products in strategic zones to increase basket size |
| **Cross-Promotions** | Design combos backed by real purchasing data, not intuition |
| **Category Management** | Optimize assortment based on product affinity |
| **E-commerce Recommendations** | "Customers who bought X also bought Y" |

This project applies **Apriori** and **FP-Growth** algorithms on ~38,000 supermarket transactions to discover actionable association rules.

## Key Results

| Metric | Value |
|--------|-------|
| Transactions analyzed | ~3,900 baskets |
| Unique products | 167 |
| Association rules (lift > 1) | 50+ |
| Actionable rules (confidence > 30%, lift > 1.2) | 15+ |

### Sample Rules Discovered

| If customer buys... | They also buy... | Confidence | Lift |
|---------------------|-----------------|------------|------|
| Root vegetables | Other vegetables | ~40% | 1.5x |
| Tropical fruit | Whole milk | ~35% | 1.3x |
| Yogurt | Whole milk | ~40% | 1.4x |

> *Exact values generated from the analysis notebook*

## Visualizations

<p align="center">
  <img src="outputs/figures/top20_products.png" width="600" alt="Top 20 Products"/>
  <br><em>Top 20 most purchased products</em>
</p>

<p align="center">
  <img src="outputs/figures/rules_visualization.png" width="700" alt="Rules Analysis"/>
  <br><em>Support vs Confidence scatter and Top Rules heatmap</em>
</p>

## Project Structure

```
market-basket-analysis/
├── README.md
├── notebooks/
│   └── market_basket_analysis.ipynb   # Full analysis with business narrative
├── src/
│   └── basket_utils.py               # Reusable functions for MBA
├── data/
│   └── supermercado.csv               # 38K+ transaction records
├── outputs/
│   └── figures/                       # Exported visualizations
├── requirements.txt
├── LICENSE
└── .gitignore
```

## Algorithms Compared

| Algorithm | Approach | Speed |
|-----------|----------|-------|
| **Apriori** | Candidate generation + pruning | Baseline |
| **FP-Growth** | Compressed FP-Tree, no candidate generation | ~2-3x faster |

Both produce identical results; FP-Growth is preferred for larger datasets.

## Quick Start

```bash
git clone https://github.com/EduardoMoraga/market-basket-analysis.git
cd market-basket-analysis
pip install -r requirements.txt
jupyter notebook notebooks/market_basket_analysis.ipynb
```

## Tech Stack

- **Python 3.11** — Core language
- **pandas / numpy** — Data manipulation
- **mlxtend** — Apriori & FP-Growth implementation
- **matplotlib / seaborn** — Statistical visualization
- **NetworkX** — Graph-based rule visualization

## About the Author

**Eduardo Moraga** — Economist & Data Scientist specializing in Trade Marketing and Business Intelligence. Currently leading BI and AI-driven optimization at [Increxa](https://increxa.com/) across LATAM.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Eduardo%20Moraga-blue?logo=linkedin)](https://www.linkedin.com/in/eduardomoragaortega/)
[![GitHub](https://img.shields.io/badge/GitHub-EduardoMoraga-black?logo=github)](https://github.com/EduardoMoraga)

---

*Part of my [Data Science Portfolio](https://github.com/EduardoMoraga) — Real-world projects at the intersection of Trade Marketing, Data Science, and AI.*
