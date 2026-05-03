import pandas as pd

# Load your CSV file
df = pd.read_csv("sales_data.csv")

# Column names (adjust if needed)
revenue_col = 'Revenue'
units_col = 'Units Sold'
stock_col = 'Stock Quantity'
price_col = 'Price'
status_col = 'Inventory Status'

# 1. Total Revenue
total_revenue = df[revenue_col].sum()

# 2. Total Units Sold
total_units = df[units_col].sum()

# 3. Total SKUs
total_skus = df.shape[0]

# 4. Stock Value
df['Stock Value'] = df[price_col] * df[stock_col]
total_stock_value = df['Stock Value'].sum()

# 5. Out of Stock
if status_col in df.columns:
    out_of_stock = df[df[status_col].str.lower() == 'out of stock'].shape[0]
else:
    out_of_stock = "Column not found"

# 6. Low Stock
if status_col in df.columns:
    low_stock = df[df[status_col].str.lower() == 'low stock'].shape[0]
else:
    low_stock = "Column not found"

# Print results
print("=" * 40)
print("SALES DATA SUMMARY")
print("=" * 40)
print(f"Total Revenue:      ${total_revenue:,.2f}")
print(f"Total Units Sold:   {total_units:,}")
print(f"Total SKUs:         {total_skus:,}")
print(f"Total Stock Value:  ${total_stock_value:,.2f}")
print(f"Out of Stock:       {out_of_stock}")
print(f"Low Stock:          {low_stock}")
