# gp_dd.py
import pandas as pd

def fetch_gp_history(gp_name="GP_X"):
    """
    模拟 GP 历史业绩
    """
    history = {
        "Year": [2018,2019,2020,2021,2022],
        "IRR": [0.12,0.15,0.09,0.2,0.18],
        "Fund_Size": [50_000_000, 60_000_000, 55_000_000, 70_000_000, 80_000_000]
    }
    df_gp = pd.DataFrame(history)
    return df_gp

def perform_due_diligence(df_gp):
    """
    DD 简单统计 IRR 平均值和波动
    """
    avg_irr = df_gp["IRR"].mean()
    irr_std = df_gp["IRR"].std()
    return {"Avg_IRR": avg_irr, "IRR_Std": irr_std}

if __name__ == "__main__":
    df_gp = fetch_gp_history()
    dd_metrics = perform_due_diligence(df_gp)
    print(dd_metrics)