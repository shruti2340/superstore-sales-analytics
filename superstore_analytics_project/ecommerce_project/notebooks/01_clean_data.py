"""
01_clean_data.py
Cleans the raw Superstore sales dataset and prepares it for SQL + Power BI.

Author: Shruti Akolkar
"""
import pandas as pd
import numpy as np

# -----------------------------
# 1. Load raw data
# -----------------------------
df = pd.read_csv('../data/raw_superstore_utf8.csv', encoding='utf-8')
print(f"Raw shape: {df.shape}")

# -----------------------------
# 2. Standardize column names (snake_case, no spaces)
# -----------------------------
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(' ', '_')
    .str.replace('-', '_')
)
print("Columns after cleaning:", df.columns.tolist())

# -----------------------------
# 3. Parse dates
# -----------------------------
df['order_date'] = pd.to_datetime(df['order_date'], format='%m/%d/%Y', errors='coerce')
df['ship_date'] = pd.to_datetime(df['ship_date'], format='%m/%d/%Y', errors='coerce')

# -----------------------------
# 4. Handle missing values
# -----------------------------
print("\nMissing values before cleaning:")
print(df.isnull().sum()[df.isnull().sum() > 0])

# product_base_margin has some missing values -> fill with category median
df['product_base_margin'] = df.groupby('product_category')['product_base_margin'] \
    .transform(lambda x: x.fillna(x.median()))

# drop any rows still missing critical fields
critical_cols = ['order_date', 'sales', 'profit', 'customer_name']
before = len(df)
df = df.dropna(subset=critical_cols)
print(f"\nDropped {before - len(df)} rows missing critical fields")

# -----------------------------
# 5. Remove duplicates
# -----------------------------
before = len(df)
df = df.drop_duplicates()
print(f"Dropped {before - len(df)} duplicate rows")

# -----------------------------
# 6. Fix data types
# -----------------------------
numeric_cols = ['order_quantity', 'sales', 'discount', 'profit', 'unit_price', 'shipping_cost']
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# -----------------------------
# 7. Feature engineering (useful for both SQL + Power BI)
# -----------------------------
df['order_year'] = df['order_date'].dt.year
df['order_month'] = df['order_date'].dt.month
df['order_month_name'] = df['order_date'].dt.strftime('%b')
df['order_quarter'] = df['order_date'].dt.quarter
df['shipping_delay_days'] = (df['ship_date'] - df['order_date']).dt.days
df['profit_margin_pct'] = (df['profit'] / df['sales'] * 100).round(2)
df['is_loss_making'] = df['profit'] < 0

# -----------------------------
# 8. Outlier flagging (not removing, just flagging for transparency)
# -----------------------------
q1, q3 = df['sales'].quantile([0.25, 0.75])
iqr = q3 - q1
upper_bound = q3 + 1.5 * iqr
df['is_sales_outlier'] = df['sales'] > upper_bound
print(f"\nFlagged {df['is_sales_outlier'].sum()} sales outliers (kept in dataset, flagged only)")

# -----------------------------
# 9. Save cleaned dataset
# -----------------------------
df.to_csv('../data/cleaned_superstore.csv', index=False)
print(f"\nFinal cleaned shape: {df.shape}")
print("Saved to ../data/cleaned_superstore.csv")

# Quick summary for sanity check
print("\n--- Quick Summary ---")
print(f"Date range: {df['order_date'].min()} to {df['order_date'].max()}")
print(f"Total sales: ${df['sales'].sum():,.2f}")
print(f"Total profit: ${df['profit'].sum():,.2f}")
print(f"Unique customers: {df['customer_name'].nunique()}")
print(f"Unique products: {df['product_name'].nunique()}")
