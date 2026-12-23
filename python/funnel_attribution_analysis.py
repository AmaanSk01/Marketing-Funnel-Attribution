"""Marketing funnel & attribution analysis.

Author: Amaan Shaikh (portfolio/demo project).
Data: illustrative demo channels defined below. No real advertiser,
customer or employer performance is claimed.
Requires: pandas
"""

import pandas as pd


def demo_channels() -> pd.DataFrame:
    return pd.DataFrame([
        # channel, spend, impressions, clicks, leads, customers, revenue, ltv
        ("Paid Search", 42000, 820000, 49200, 6150, 1845, 221400, 180),
        ("Paid Social", 36000, 1400000, 42000, 4200, 1050, 115500, 155),
        ("Email", 6000, 240000, 19200, 3840, 1536, 199680, 210),
        ("Affiliates", 18000, 500000, 20000, 2000, 700, 73500, 140),
        ("Display", 24000, 2100000, 21000, 1260, 252, 27720, 125),
    ], columns=["channel", "spend", "impressions", "clicks", "leads",
                "customers", "attributed_revenue", "ltv_per_customer"])


def add_metrics(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["ctr"] = out["clicks"] / out["impressions"]
    out["click_to_lead"] = out["leads"] / out["clicks"]
    out["lead_to_customer"] = out["customers"] / out["leads"]
    out["roas"] = out["attributed_revenue"] / out["spend"]
    out["cac"] = out["spend"] / out["customers"]
    out["ltv_to_cac"] = out["ltv_per_customer"] / out["cac"]
    return out.sort_values("roas", ascending=False)


def budget_simulator(df: pd.DataFrame, shift_pct: float = 20.0) -> pd.DataFrame:
    """Move budget to the best simulated ROAS channel.

    Uses diminishing returns (exponent 0.82). This is a demo scenario
    tool, not a forecast: real response curves must be estimated from
    controlled tests or credible incrementality evidence.
    """
    out = add_metrics(df)
    best = out.iloc[0]["channel"]
    moved = out["spend"].sum() * shift_pct / 100
    others = out.loc[out["channel"] != best, "spend"].sum()
    out["sim_spend"] = out.apply(
        lambda r: r["spend"] + moved if r["channel"] == best
        else r["spend"] - moved * r["spend"] / others, axis=1)
    scale = out["sim_spend"] / out["spend"]
    out["sim_customers"] = out["customers"] * scale ** 0.82
    out["sim_revenue"] = out["attributed_revenue"] * scale ** 0.82
    out["sim_roas"] = out["sim_revenue"] / out["sim_spend"]
    out["sim_cac"] = out["sim_spend"] / out["sim_customers"]
    return out


def main() -> None:
    channels = demo_channels()
    print("DEMO DATA: illustrative channels only")
    print(add_metrics(channels).round(2).to_string(index=False))
    print("\nBudget-shift scenario (20% to best simulated ROAS channel):")
    cols = ["channel", "sim_spend", "sim_customers", "sim_revenue", "sim_roas", "sim_cac"]
    print(budget_simulator(channels)[cols].round(2).to_string(index=False))


if __name__ == "__main__":
    main()
