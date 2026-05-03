from groq import Groq

# Option 1: Pass your key directly (not recommended for sharing code)
import os
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

prompt = input("Prompt: ")

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",   # use a valid model name
    messages=[{"role": "user", "content": prompt}],
)

print(response.choices[0].message.content)
