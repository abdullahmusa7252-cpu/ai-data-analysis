import pandas as pd

# Load the data
df = pd.read_csv("sales_data.csv")

# Calculate Revenue and Stock Value
df['Revenue'] = df['Price'] * df['Units Sold']
df['Stock Value'] = df['Price'] * df['Stock Quantity']

# Basic metrics
total_revenue = df['Revenue'].sum()
total_units = df['Units Sold'].sum()
total_skus = df.shape[0]
total_stock_value = df['Stock Value'].sum()

# Inventory status counts (actual from CSV)
status_counts = df['Inventory Status'].value_counts()

# Get specific values (using .get() to avoid errors if status missing)
out_of_stock = status_counts.get('out of stock', 0)
low_stock = status_counts.get('low stock', 0)

# Print to terminal
print("=" * 50)
print("SALES DATA SUMMARY")
print("=" * 50)
print(f"Total Revenue:      ${total_revenue:,.2f}")
print(f"Total Units Sold:   {total_units:,}")
print(f"Total SKUs:         {total_skus:,}")
print(f"Total Stock Value:  ${total_stock_value:,.2f}")
print(f"Out of Stock:       {out_of_stock}")
print(f"Low Stock:          {low_stock}")

print("\n" + "=" * 50)
print("INVENTORY STATUS BREAKDOWN")
print("=" * 50)
for status, count in status_counts.items():
    print(f"  {status}: {count}")

# Save to a file
with open("sales_summary.txt", "w") as f:
    f.write("SALES DATA SUMMARY\n")
    f.write("=" * 50 + "\n")
    f.write(f"Total Revenue:      ${total_revenue:,.2f}\n")
    f.write(f"Total Units Sold:   {total_units:,}\n")
    f.write(f"Total SKUs:         {total_skus:,}\n")
    f.write(f"Total Stock Value:  ${total_stock_value:,.2f}\n")
    f.write(f"Out of Stock:       {out_of_stock}\n")
    f.write(f"Low Stock:          {low_stock}\n\n")
    f.write("INVENTORY STATUS BREAKDOWN\n")
    f.write("-" * 30 + "\n")
    for status, count in status_counts.items():
        f.write(f"  {status}: {count}\n")

print("\n" + "=" * 50)
print("Results saved to 'sales_summary.txt'")
