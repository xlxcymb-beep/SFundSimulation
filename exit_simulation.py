# exit_simulation.py

import numpy as np

from config import VALUATION_FILE, EXIT_FILE, EXIT_PROBABILITY, RANDOM_SEED
from debug_utils import load_csv, save_csv, debug_df


def simulate_exit(df, global_exit_probability=EXIT_PROBABILITY):
    np.random.seed(RANDOM_SEED)

    df = df.copy()

    df["Adjusted_Exit_Probability"] = (
        0.5 * df["Exit_Probability"] + 0.5 * global_exit_probability
    )

    random_draws = np.random.rand(len(df))

    df["Exit_Success"] = random_draws < df["Adjusted_Exit_Probability"]

    df["Realized_Exit_Value"] = df.apply(
        lambda row: row["Base_Case_Exit_Value"] if row["Exit_Success"] else row["Current_NAV"] * 0.8,
        axis=1
    )

    df["Realized_Profit"] = df["Realized_Exit_Value"] - df["Purchase_Price"]

    df["Realized_MOIC"] = df["Realized_Exit_Value"] / df["Purchase_Price"]

    return df


def run_exit_simulation():
    df = load_csv(VALUATION_FILE)

    debug_df(df, "Before Exit Simulation")

    df_exit = simulate_exit(df)

    debug_df(df_exit, "Step 5 - Exit Simulation")

    save_csv(df_exit, EXIT_FILE)

    return df_exit


if __name__ == "__main__":
    run_exit_simulation()