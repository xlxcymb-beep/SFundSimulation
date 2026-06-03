# portfolio.py

import pandas as pd

from config import EXIT_FILE, PORTFOLIO_FILE, METRICS_FILE
from debug_utils import load_csv, save_csv, debug_df


def simulate_portfolio_monitoring(df):
    df = df.copy()

    df["Year_1_Cash_Distribution"] = df["Realized_Exit_Value"] * 0.20
    df["Year_2_Cash_Distribution"] = df["Realized_Exit_Value"] * 0.30
    df["Remaining_NAV"] = df["Realized_Exit_Value"] * 0.50

    df["Monitoring_Flag"] = df.apply(
        lambda row: "High Priority"
        if row["Status"] in ["Watchlist", "Delayed"] or row["Exit_Success"] is False
        else "Normal",
        axis=1
    )

    return df


def aggregate_portfolio_metrics(df):
    total_purchase_price = df["Purchase_Price"].sum()
    total_realized_value = df["Realized_Exit_Value"].sum()
    total_distributions = (
        df["Year_1_Cash_Distribution"].sum()
        + df["Year_2_Cash_Distribution"].sum()
    )
    remaining_nav = df["Remaining_NAV"].sum()

    dpi = total_distributions / total_purchase_price
    rvpi = remaining_nav / total_purchase_price
    tvpi = dpi + rvpi
    gross_moic = total_realized_value / total_purchase_price
    avg_expected_irr = df["Expected_IRR"].mean()
    weighted_expected_irr = (df["NAV_Weight"] * df["Expected_IRR"]).sum()

    metrics = pd.DataFrame([{
        "Total_Purchase_Price": total_purchase_price,
        "Total_Realized_Value": total_realized_value,
        "Total_Distributions": total_distributions,
        "Remaining_NAV": remaining_nav,
        "DPI": dpi,
        "RVPI": rvpi,
        "TVPI": tvpi,
        "Gross_MOIC": gross_moic,
        "Avg_Expected_IRR": avg_expected_irr,
        "Weighted_Expected_IRR": weighted_expected_irr
    }])

    return metrics


def run_portfolio():
    df = load_csv(EXIT_FILE)

    debug_df(df, "Before Portfolio Monitoring")

    df_portfolio = simulate_portfolio_monitoring(df)

    debug_df(df_portfolio, "Step 6 - Portfolio Monitoring")

    save_csv(df_portfolio, PORTFOLIO_FILE)

    metrics = aggregate_portfolio_metrics(df_portfolio)

    debug_df(metrics, "Step 7 - Portfolio Metrics")

    save_csv(metrics, METRICS_FILE)

    return df_portfolio, metrics


if __name__ == "__main__":
    run_portfolio()