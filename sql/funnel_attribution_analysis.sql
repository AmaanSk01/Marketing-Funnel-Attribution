-- Marketing funnel & attribution analysis
-- Author: Amaan Shaikh | Portfolio/demo project
-- Data: demo campaign data only; no real advertiser or employer results.
-- Assumes campaign_daily(date, channel, campaign, impressions, clicks, leads,
--   customers, spend, attributed_revenue, ltv_per_customer)

-- 1) Funnel by channel with stage conversion rates
SELECT
    channel,
    SUM(impressions) AS impressions,
    SUM(clicks) AS clicks,
    SUM(leads) AS leads,
    SUM(customers) AS customers,
    100.0 * SUM(clicks) / NULLIF(SUM(impressions), 0) AS click_through_rate_pct,
    100.0 * SUM(leads) / NULLIF(SUM(clicks), 0) AS click_to_lead_pct,
    100.0 * SUM(customers) / NULLIF(SUM(leads), 0) AS lead_to_customer_pct
FROM campaign_daily
GROUP BY channel
ORDER BY customers DESC;

-- 2) ROAS, CAC, LTV and LTV:CAC by channel
SELECT
    channel,
    SUM(spend) AS spend,
    SUM(attributed_revenue) AS attributed_revenue,
    SUM(attributed_revenue) / NULLIF(SUM(spend), 0) AS roas,
    SUM(spend) / NULLIF(SUM(customers), 0) AS cac,
    AVG(ltv_per_customer) AS average_ltv,
    AVG(ltv_per_customer) / NULLIF(SUM(spend) / NULLIF(SUM(customers), 0), 0) AS ltv_to_cac
FROM campaign_daily
GROUP BY channel
ORDER BY roas DESC;

-- 3) Weekly trend (adapt DATE_TRUNC to your SQL dialect)
SELECT
    DATE_TRUNC('week', date) AS week_start,
    channel,
    SUM(spend) AS spend,
    SUM(customers) AS customers,
    SUM(attributed_revenue) / NULLIF(SUM(spend), 0) AS roas
FROM campaign_daily
GROUP BY DATE_TRUNC('week', date), channel
ORDER BY week_start, channel;

-- 4) Campaign efficiency ranking within channel
SELECT
    channel, campaign, SUM(spend) AS spend, SUM(customers) AS customers,
    SUM(attributed_revenue) / NULLIF(SUM(spend), 0) AS roas,
    RANK() OVER (PARTITION BY channel
                 ORDER BY SUM(attributed_revenue) / NULLIF(SUM(spend), 0) DESC) AS roas_rank
FROM campaign_daily
GROUP BY channel, campaign
HAVING SUM(spend) >= 500
ORDER BY channel, roas_rank;

-- 5) Attribution sensitivity: illustrative model factors on demo data.
-- Attribution allocates credit; it does not prove causation.
SELECT
    channel,
    SUM(attributed_revenue) AS last_click_revenue,
    SUM(attributed_revenue) * 0.92 AS first_click_scenario_revenue,
    SUM(attributed_revenue) * 1.06 AS linear_scenario_revenue
FROM campaign_daily
GROUP BY channel
ORDER BY last_click_revenue DESC;
