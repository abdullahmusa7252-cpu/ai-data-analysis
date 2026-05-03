import pandas as pd

df = pd.read_csv('sales_data.csv')

# Get all unique company names
unique_companies = df['Company'].unique()

# Create a mapping from original name to anonymised name
mapping = {name: f'Company_{i+1}' for i, name in enumerate(unique_companies)}

# Apply the mapping
df['Company'] = df['Company'].map(mapping)

# Save the file
df.to_csv('sales_data.csv', index=False)

print(f"Replaced {len(unique_companies)} distinct company names.")
print("First 10 anonymised names:", sorted(df['Company'].unique())[:10])
