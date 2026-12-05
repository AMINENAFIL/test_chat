"""Entry point for the CSV Data Reader project."""
from pathlib import Path

from src.data_loader import load_csv
from src.data_cleaning import clean_data, show_data_quality
from src.data_analysis import show_overview, show_summary
from src.visualization import save_charts

# Change this value to the name of your CSV file in the data/ folder.
CSV_FILE = Path("data/dataset.csv")
# Set to True if you want to remove duplicates and fill missing values.
CLEAN_DATA = False


def main() -> None:
    try:
        df = load_csv(CSV_FILE)
        show_overview(df)
        show_data_quality(df)

        data_to_analyze = clean_data(df) if CLEAN_DATA else df
        if CLEAN_DATA:
            print("\\nCleaning applied.")

        show_summary(data_to_analyze)
        save_charts(data_to_analyze)
    except (FileNotFoundError, ValueError, pd.errors.ParserError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    import pandas as pd
    main()
