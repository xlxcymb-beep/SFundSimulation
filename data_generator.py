# data_generator.py

import numpy as np
import pandas as pd

from config import (
    NUM_PROJECTS,
    RANDOM_SEED,
    RAW_DATA_DIR,
    PROCESSED_DATA_DIR,
    OUTPUT_DIR,
    RAW_PROJECT_FILE,
)

from debug_utils import ensure_dirs, debug_df, save_csv


def generate_raw_projects(num_projects=NUM_PROJECTS):
    np.random.seed(RANDOM_SEED)

    df = pd.DataFrame({
        "Project_ID": [f"P{i+1:02d}" for i in range(num_projects)],
        "Company_Name": [f"PortfolioCo_{i+1}" for i in range(num_projects)],
        "Industry": np.random.choice(
            ["Technology", "Healthcare", "Consumer", "Energy", "Industrial"],
            num_projects
        ),
        "Investment_Cost": np.random.randint(3_000_000, 15_000_000, num_projects),
        "Current_NAV": np.random.randint(4_000_000, 20_000_000, num_projects),
        "Revenue_Growth": np.round(np.random.uniform(0.05, 0.45, num_projects), 3),
        "EBITDA_Margin": np.round(np.random.uniform(0.10, 0.40, num_projects), 3),
        "Expected_IRR": np.round(np.random.uniform(0.06, 0.28, num_projects), 3),
        "Expected_Multiple": np.round(np.random.uniform(1.2, 3.5, num_projects), 2),
        "Exit_Probability": np.round(np.random.uniform(0.35, 0.90, num_projects), 3),
        "Exit_Type": np.random.choice(["IPO", "M&A", "Secondary Sale"], num_projects),
        "Status": np.random.choice(["On Track", "Watchlist", "Delayed"], num_projects)
    })

    return df


def run_data_generation():
    ensure_dirs(RAW_DATA_DIR, PROCESSED_DATA_DIR, OUTPUT_DIR)

    df = generate_raw_projects()
    debug_df(df, "Step 1 - Raw Project Data")

    save_csv(df, RAW_PROJECT_FILE)

    return df


if __name__ == "__main__":
    run_data_generation()