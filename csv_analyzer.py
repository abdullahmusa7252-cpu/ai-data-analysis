import pandas as pd
from groq import Groq

# Setup Groq client
import os
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# Load your CSV file
df = pd.read_csv("titanic.csv")

# Preview first 10 rows
csv_preview = df.head(10).to_string()

# Send to AI for analysis
chat = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "user",
            "content": f"Analyze this CSV data and give me:\n1. Column names\n2. Patterns you see\n3. A short summary\n\nData:\n{csv_preview}"
        }
    ]
)

# Print the AI response
print(chat.choices[0].message.content)
