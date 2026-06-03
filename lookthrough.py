# lookthrough.py

from config import SCREENED_PROJECT_FILE, LOOKTHROUGH_FILE
from debug_utils import load_csv, save_csv, debug_df


def calculate_lookthrough(df):
    df = df.copy()

    total_nav = df["Current_NAV"].sum()

    if total_nav == 0:
        raise ValueError("Total NAV is zero. Cannot calculate NAV weight.")

    df["NAV_Weight"] = df["Current_NAV"] / total_nav
    df["NAV_Contribution_Rank"] = df["Current_NAV"].rank(
        ascending=False,
        method="dense"
    ).astype(int)

    df["Weighted_IRR_Contribution"] = df["NAV_Weight"] * df["Expected_IRR"]

    return df


def run_lookthrough():
    df = load_csv(SCREENED_PROJECT_FILE)

    debug_df(df, "Before Look-through Analysis")

    df_lookthrough = calculate_lookthrough(df)

    debug_df(df_lookthrough, "Step 3 - Look-through Analysis")

    save_csv(df_lookthrough, LOOKTHROUGH_FILE)

    return df_lookthrough


if __name__ == "__main__":
    run_lookthrough()