import pandas as pd
import os

# ==========================================
# PROJECT PATH
# ==========================================

PROJECT_PATH = r"C:\Users\ab\Desktop\ProfitGaurd"

os.chdir(PROJECT_PATH)

print("=" * 50)
print("PROFITGUARD ETL PIPELINE STARTED")
print("=" * 50)

# ==========================================
# EXTRACT
# ==========================================

print("\nLoading dataset...")

orders = pd.read_excel(
    "data/raw/Sample-Superstore.xlsx",
    sheet_name="Orders"
)

print("Dataset loaded successfully.")

# ==========================================
# TRANSFORM
# ==========================================

print("\nRunning data quality checks...")

orders_clean = orders.copy()

# Standardize column names
orders_clean.columns = (
    orders_clean.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

duplicates = orders_clean.duplicated().sum()

missing_values = orders_clean.isnull().sum()

# ==========================================
# DATA QUALITY REPORT
# ==========================================

print("\nDATA QUALITY REPORT")
print("-" * 50)

print(f"Rows: {orders_clean.shape[0]}")
print(f"Columns: {orders_clean.shape[1]}")
print(f"Duplicates: {duplicates}")

print("\nMissing Values:")
print(missing_values)

# ==========================================
# LOAD
# ==========================================

orders_clean.to_csv(
    "data/cleaned/clean_superstore.csv",
    index=False
)

print("\nClean dataset exported successfully.")

print("\nETL PIPELINE COMPLETED")
print("=" * 50)