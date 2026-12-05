"""Save simple charts for numeric dataset columns."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def save_charts(df: pd.DataFrame, output_dir: str | Path = "outputs/charts") -> None:
    """Save one histogram per numeric column and a correlation heatmap."""
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    numeric = df.select_dtypes(include="number")

    if numeric.empty:
        print("No numeric columns available; charts were not generated.")
        return

    for column in numeric.columns:
        values = numeric[column].dropna()
        if values.empty:
            continue
        fig, ax = plt.subplots(figsize=(8, 5))
        ax.hist(values, bins=20, edgecolor="black")
        ax.set(title=f"Distribution of {column}", xlabel=column, ylabel="Frequency")
        fig.tight_layout()
        safe_name = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in str(column))
        fig.savefig(output_path / f"{safe_name}_histogram.png", dpi=150)
        plt.close(fig)

    if numeric.shape[1] >= 2:
        corr = numeric.corr(numeric_only=True)
        fig, ax = plt.subplots(figsize=(8, 6))
        image = ax.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
        ax.set_xticks(range(len(corr.columns)), labels=corr.columns, rotation=45, ha="right")
        ax.set_yticks(range(len(corr.columns)), labels=corr.columns)
        ax.set_title("Feature Correlation")
        fig.colorbar(image, ax=ax, label="Correlation")
        fig.tight_layout()
        fig.savefig(output_path / "correlation_heatmap.png", dpi=150)
        plt.close(fig)

    print(f"Charts saved in: {output_path}")
