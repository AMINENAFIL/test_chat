# CSV Data Reader

A beginner-friendly Python project that loads a CSV file, inspects and cleans its data, prints useful statistics, and saves charts.

## Features
- Load CSV files with pandas
- Display dataset preview, shape, columns, and data types
- Report missing values and duplicate rows
- Optional cleaning of duplicates and missing values
- Generate numeric summary statistics
- Save histograms and a correlation heatmap when numeric columns are available

## Project structure
```text
csv-data-reader/
├── data/                 # Put your CSV file here
│   └── .gitkeep
├── outputs/charts/       # Generated charts
│   └── .gitkeep
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── data_cleaning.py
│   ├── data_analysis.py
│   ├── visualization.py
│   └── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Requirements
- Python 3.9+

Install dependencies:
```bash
python -m pip install -r requirements.txt
```

## Run
1. Copy your CSV file into the `data/` folder.
2. Open `src/main.py` and change `CSV_FILE` to your filename if needed.
3. From the project root, run:
```bash
python -m src.main
```

By default, the script reads `data/dataset.csv`, keeps the original data unchanged, and saves charts in `outputs/charts/`.

To clean the data before analysis, set `CLEAN_DATA = True` in `src/main.py`. Cleaning removes duplicate rows and fills numeric missing values with their column median and text missing values with their column mode (or an empty string when no mode exists).

## Notes
- Do not commit private or sensitive datasets. The `.gitignore` excludes CSV files in `data/`; add your own dataset locally.
- The charts are generated only for numeric columns.
