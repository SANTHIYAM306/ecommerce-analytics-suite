# Omnichannel Growth & Profit Recovery Suite
## Phase 1 — Digital Leak Recovery

### Project Overview
An end-to-end e-commerce analytics project that identifies checkout funnel leakage 
and builds an ML-based intent scoring model to recover lost conversions.

### Key Findings
- 44.6% of customers above $80 price point drop off at the shipping page
- Built a Logistic Regression intent classifier (59% accuracy on simulated data)
- Discount Sensitivity Matrix shows high-intent + high-price users need targeted offers

### Tech Stack
- Python (pandas, numpy, seaborn, matplotlib, scikit-learn)
- Jupyter Notebook

### Files
| File | Description |
|------|-------------|
| phase1_funnel_analysis.ipynb | Main analysis notebook |
| ecommerce_sessions.csv | Generated dataset (1000 sessions) |
| funnel_chart.png | Checkout funnel visualization |
| shipping_dropoff.png | Price bracket drop-off analysis |
| intent_heatmap.png | Discount sensitivity matrix |

### How to Run
```bash
pip install pandas numpy seaborn matplotlib scikit-learn jupyter
jupyter notebook
```
Open `phase1_funnel_analysis.ipynb` and run all cells.

### Results
- Identified shipping price shock as primary leakage point
- Segmented users into Low / Medium / High intent groups
- Built discount targeting strategy saving estimated 40% promo spend
