# valuation.py

from config import LOOKTHROUGH_FILE, VALUATION_FILE, DISCOUNT_RATE
from debug_utils import load_csv, save_csv, debug_df


def apply_discount_valuation(df, discount_rate=DISCOUNT_RATE):
    df = df.copy()

    df["Discount_Rate"] = discount_rate
    df["Purchase_Price"] = df["Current_NAV"] * (1 - discount_rate)

    df["Implied_Uplift_To_NAV"] = df["Current_NAV"] / df["Purchase_Price"] - 1

    df["Base_Case_Exit_Value"] = df["Current_NAV"] * df["Expected_Multiple"]

    df["Expected_Profit"] = df["Base_Case_Exit_Value"] - df["Purchase_Price"]

    df["Expected_MOIC"] = df["Base_Case_Exit_Value"] / df["Purchase_Price"]

    return df


def run_valuation():
    df = load_csv(LOOKTHROUGH_FILE)

    debug_df(df, "Before Valuation")

    df_valuation = apply_discount_valuation(df)

    debug_df(df_valuation, "Step 4 - Discount Valuation")

    save_csv(df_valuation, VALUATION_FILE)

    return df_valuation


if __name__ == "__main__":
    run_valuation()