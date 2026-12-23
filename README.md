# Marketing Funnel & Attribution Analytics

**Author:** Amaan Shaikh  
**Project type:** Portfolio / demo project  
**Data status:** Demo data only. This project does not use real advertiser, customer or employer data, and no real campaign performance is claimed.

## Overview
This project examines a marketing funnel from impressions and clicks through to conversion and customer value. It focuses on attribution, channel efficiency and budget-allocation scenarios using SQL, Python and DAX.

## Key measures
- **ROAS** — revenue attributed to advertising divided by advertising spend
- **CAC** — customer acquisition cost
- **LTV** — estimated customer lifetime value
- **Funnel conversion rates** — movement between awareness, consideration, conversion and retention stages
- **LTV:CAC ratio** — a directional efficiency check, interpreted with payback period and margin

## Questions explored
- Where does the funnel lose the most potential customers?
- How do ROAS, CAC and LTV differ by channel, campaign and audience segment?
- How does the choice of attribution model change which channels appear effective?
- What happens to expected conversions and acquisition cost when budget is shifted between channels?

## Tools and methods
- **SQL** — funnel construction, channel aggregation and cohort analysis
- **Python** — data cleaning, exploratory analysis and scenario modelling
- **DAX** — reusable dashboard measures for ROAS, CAC, LTV and conversion rates
- **AI budget simulator** — a demo what-if tool for exploring budget reallocation under stated assumptions; its outputs are scenarios, not forecasts or guarantees

## Approach
1. Validate demo campaign and conversion data and document attribution windows.
2. Build a consistent funnel with explicit denominators at each stage.
3. Compare channels on efficiency and value, not clicks or revenue alone.
4. Test attribution assumptions and show how conclusions change.
5. Use the budget simulator to explore trade-offs and record its assumptions and limits.

## Limitations
- All data are demo data created for portfolio purposes.
- Attribution is an allocation model, not proof that a channel caused a conversion.
- Simulator results depend entirely on the assumptions entered.
- No employer, client or production deployment is claimed.

## Repository status
This repository currently contains the project README. Source files, queries, measures and dashboard assets can be added as they are prepared for publication.
