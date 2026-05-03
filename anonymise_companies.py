import pandas as pd

# Load the data
df = pd.read_csv('sales_data.csv')

# Define the exact original names you want to replace
original_names = [
    'FESTLE', 'Krat Heinz', 'Unilever', 'Mars Inc. (EU)', 'Amul',
    'Organic Valley', 'Kellogg’s', 'COCA-COLA', 'Krat Heinz LLC',
    'Tilamook', 'Sik', 'Unilever (EU)', 'General Mills', 'Mondelez LLC',
    'Smithfield', 'Hagen-Dazs', 'coca-cola', 'popsico', 'Mondelez',
    'PEPESCO Co.', 'General Mills Co.', 'Chobani', 'Stonvield',
    'Conga', 'Kellogg’s (EU)'
]

# Create a mapping to anonymised names (Company_1, Company_2, ...)
mapping = {name: f'Company_{i+1}' for i, name in enumerate(original_names)}

# Apply the replacement
df['Company'] = df['Company'].replace(mapping)

# Save back to the same file
df.to_csv('sales_data.csv', index=False)

print(f"Replaced {len(mapping)} company names with anonymised versions.")
print("Sample of updated companies:")
print(df['Company'].unique()[:10])
