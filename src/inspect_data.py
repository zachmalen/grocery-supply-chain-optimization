from pathlib import Path
import pandas as pd

# Locate the project directory
ROOT = Path(__file__).resolve().parents[1]

# Locate the raw datasets
DATA_DIR = ROOT / "data" / "raw"

# Display available CSV files and their sizes
for file in DATA_DIR.glob("*.csv"):
    size_mb = file.stat().st_size / (1024 ** 2)
    print(f"{file.name}: {size_mb:,.2f} MB")

# Load only the first 1,000 sales records
sales = pd.read_csv(
    DATA_DIR / "train.csv",
    nrows=1000
)

# Load the smaller datasets
items = pd.read_csv(DATA_DIR / "items.csv")
stores = pd.read_csv(DATA_DIR / "stores.csv")

# Preview the sales data
print("\nSALES DATA")
print(sales.head())

print("\nSALES DATA COLUMNS")
print(sales.columns.tolist())

print("\nPRODUCT DATA")
print(items.head())

print("\nSTORE DATA")
print(stores.head())

print("\nDATASET DIMENSIONS")
print("Sales sample:", sales.shape)
print("Items:", items.shape)
print("Stores:", stores.shape)