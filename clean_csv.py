import pandas as pd

# Load your CSV file
df = pd.read_csv("sales_data.csv")

# Check for missing values
print("Missing values per column:")
print(df.isnull().sum())

# Remove duplicates
df_cleaned = df.drop_duplicates()
print(f"\nRows before cleaning: {len(df)}")
print(f"Rows after cleaning: {len(df_cleaned)}")

# Summary statistics
print("\nSummary statistics:")
print(df_cleaned.describe())

# Save the cleaned file
df_cleaned.to_csv("sales_data_cleaned.csv", index=False)
print("\nCleaned CSV saved as 'sales_data_cleaned.csv'")
