# debug_utils.py

import pandas as pd


def ensure_dirs(*dirs):
    for d in dirs:
        d.mkdir(parents=True, exist_ok=True)


def debug_df(df: pd.DataFrame, name: str):
    print("\n" + "=" * 70)
    print(f"DEBUG: {name}")
    print("=" * 70)
    print("Shape:", df.shape)
    print("\nColumns:")
    print(df.columns.tolist())
    print("\nHead:")
    print(df.head())
    print("\nMissing Values:")
    print(df.isna().sum())
    print("\nDtypes:")
    print(df.dtypes)
    print("=" * 70 + "\n")


def save_csv(df: pd.DataFrame, path):
    df.to_csv(path, index=False)
    print(f"Saved file: {path}")


def load_csv(path):
    print(f"Loading file: {path}")
    return pd.read_csv(path)