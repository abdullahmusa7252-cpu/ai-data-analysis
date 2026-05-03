import os
import pandas as pd
from groq import Groq

# Load data
df = pd.read_csv("sales_data.csv")

# Compute metrics
most_expensive = f"{df.loc[df['Price'].idxmax()]['Product Name']} (${df.loc[df['Price'].idxmax()]['Price']})"
total_products = len(df)
unknown_count = df['Expired'].str.lower().eq('unknown').sum()
latest_arrival = df['Arrival Date'].max()
expired_companies = df[df['Expired'].str.lower() == 'yes']['Company'].nunique()

print("="*50)
print("SALES DATA INSIGHTS")
print("="*50)
print(f"1. Most expensive product : {most_expensive}")
print(f"2. Total products         : {total_products}")
print(f"3. Unknown expiry status  : {unknown_count}")
print(f"4. Latest arrival date    : {latest_arrival}")
print(f"5. Companies with expired : {expired_companies}")
print()

# AI summary
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
prompt = f"""
Here are insights from a product dataset:
- Most expensive: {most_expensive}
- Total products: {total_products}
- Unknown expiry: {unknown_count}
- Latest arrival: {latest_arrival}
- Companies with expired products: {expired_companies}

Write a short business summary highlighting data quality issues and inventory risks.
"""
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role": "user", "content": prompt}],
    max_tokens=400,
)
print("="*50)
print("GROQ AI EXECUTIVE SUMMARY")
print("="*50)
print(response.choices[0].message.content)
