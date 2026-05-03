import pandas as pd

# Load the messy sales data
df = pd.read_csv("sales_data.csv")

# 1. Most priciest product
max_price_row = df.loc[df['Price'].idxmax()]
most_expensive = f"{max_price_row['Product Name']} (${max_price_row['Price']})"

# 2. How many extra products? (total number of products)
total_products = len(df)

# 3. How many of them are unknown? (Expired status = "Unknown")
unknown_count = df['Expired'].str.lower().eq('unknown').sum()

# 4. Latest arrival date
latest_arrival = df['Arrival Date'].max()

# 5. Number of companies which are expired (distinct companies that have at least one expired product)
expired_companies = df[df['Expired'].str.lower() == 'yes']['Company'].nunique()

# Print results
print("="*50)
print("SALES DATA INSIGHTS")
print("="*50)
print(f"1. Most priciest product: {most_expensive}")
print(f"2. Total number of products: {total_products}")
print(f"3. Products with 'Unknown' expired status: {unknown_count}")
print(f"4. Latest arrival date: {latest_arrival}")
print(f"5. Number of distinct companies with expired products: {expired_companies}")
