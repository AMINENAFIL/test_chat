"""Load CSV datasets safely."""
from pathlib import Path
import pandas as pd


def load_csv(file_path: str | Path) -> pd.DataFrame:
    """Read a CSV file and return it as a pandas DataFrame."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(
            f"CSV file not found: {path}. Put your dataset in the data/ folder."
        )
    if path.suffix.lower() != ".csv":
        raise ValueError("The input file must have a .csv extension.")
    return pd.read_csv(path)
