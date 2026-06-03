# screening.py

from config import RAW_PROJECT_FILE, SCREENED_PROJECT_FILE, MIN_IRR
from debug_utils import load_csv, save_csv, debug_df


def screen_projects(df, min_irr=MIN_IRR):
    df_screened = df[df["Expected_IRR"] >= min_irr].copy()
    df_screened = df_screened.reset_index(drop=True)

    df_screened["Screening_Result"] = "Pass"

    return df_screened


def run_screening():
    df = load_csv(RAW_PROJECT_FILE)

    debug_df(df, "Before Screening")

    df_screened = screen_projects(df)

    debug_df(df_screened, "Step 2 - Screened Projects")

    save_csv(df_screened, SCREENED_PROJECT_FILE)

    return df_screened


if __name__ == "__main__":
    run_screening()