"""Data quality checks and optional cleaning."""
import pandas as pd


def show_data_quality(df: pd.DataFrame) -> None:
    """Print missing values and duplicate-row counts."""
    print("\\n--- Data quality ---")
    print("Missing values per column:")
    print(df.isna().sum().to_string())
    print(f"Duplicate rows: {df.duplicated().sum()}")


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Return a cleaned copy without modifying the original DataFrame."""
    cleaned = df.copy()
    cleaned = cleaned.drop_duplicates()

    for column in cleaned.columns:
        if cleaned[column].isna().sum() == 0:
            continue
        if pd.api.types.is_numeric_dtype(cleaned[column]):
            median = cleaned[column].median()
            cleaned[column] = cleaned[column].fillna(median)
        else:
            modes = cleaned[column].mode(dropna=True)
            replacement = modes.iloc[0] if not modes.empty else ""
            cleaned[column] = cleaned[column].fillna(replacement)
    return cleaned
