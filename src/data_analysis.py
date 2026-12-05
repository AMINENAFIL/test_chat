"""Basic dataset analysis helpers."""
import pandas as pd


def show_overview(df: pd.DataFrame) -> None:
    """Display the main information about a DataFrame."""
    print("\\n--- Dataset preview ---")
    print(df.head())
    print(f"\\nRows: {df.shape[0]} | Columns: {df.shape[1]}")
    print("\\n--- Column types ---")
    print(df.dtypes.to_string())


def show_summary(df: pd.DataFrame) -> None:
    """Display descriptive statistics for numeric columns."""
    print("\\n--- Numeric summary ---")
    numeric = df.select_dtypes(include="number")
    if numeric.empty:
        print("No numeric columns found.")
    else:
        print(numeric.describe().to_string())
