# config.py

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

RAW_DATA_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DATA_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR / "outputs"

NUM_PROJECTS = 12
RANDOM_SEED = 42

MIN_IRR = 0.10
DISCOUNT_RATE = 0.15
EXIT_PROBABILITY = 0.70

RAW_PROJECT_FILE = RAW_DATA_DIR / "01_raw_projects.csv"
SCREENED_PROJECT_FILE = PROCESSED_DATA_DIR / "02_screened_projects.csv"
LOOKTHROUGH_FILE = PROCESSED_DATA_DIR / "03_lookthrough_projects.csv"
VALUATION_FILE = PROCESSED_DATA_DIR / "04_discounted_projects.csv"
EXIT_FILE = PROCESSED_DATA_DIR / "05_exit_simulation.csv"
PORTFOLIO_FILE = PROCESSED_DATA_DIR / "06_portfolio_monitoring.csv"
METRICS_FILE = OUTPUT_DIR / "07_portfolio_metrics.csv"