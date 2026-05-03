import os
import pandas as pd
from groq import Groq

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

df = pd.read_csv("titanic.csv")
preview = df.head(10).to_string()

prompt = f"""
Analyze this CSV data and provide key insights:

{preview}

Give me:
1. What columns are in this data?
2. Two interesting patterns or observations.
3. One sentence summary.
"""

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role": "user", "content": prompt}],
    max_tokens=500,
)

print("=" * 50)
print("GROQ CSV ANALYSIS")
print("=" * 50)
print(response.choices[0].message.content)
