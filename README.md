# Marketing Funnel & Attribution Analytics

**Author:** Amaan Shaikh  
**Project type:** Portfolio / demo project  
**Data status:** Demo data only. This project does not use real advertiser, customer or employer data, and no real campaign performance is claimed.

## Overview
This project examines a marketing funnel from impressions and clicks through to conversion and customer value, focusing on attribution, channel efficiency and budget-allocation scenarios using SQL, Python, DAX and an interactive HTML dashboard.

## Repository structure
- `dashboard/index.html` — interactive demo dashboard with attribution-model selector and AI budget simulator
- `sql/funnel_attribution_analysis.sql` — funnel, ROAS/CAC/LTV, trend, ranking and attribution-sensitivity queries
- `python/funnel_attribution_analysis.py` — demo channel metrics and diminishing-returns budget simulator (pandas)
- `dax/measures.dax` — Power BI measures for funnel rates, ROAS, CAC, LTV:CAC and simulated spend/revenue

## Key measures
- **ROAS**, **CAC**, **LTV**, **LTV:CAC** and stage-by-stage funnel conversion rates, each with explicit denominators.

## Limitations
- All data are demo data created for portfolio purposes.
- Attribution allocates credit; it does not prove a channel caused a conversion.
- Simulator outputs are scenarios based on assumptions, not forecasts or guarantees.
- No employer, client or production deployment is claimed.
