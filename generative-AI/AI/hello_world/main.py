from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key="AQ.Ab8RN6Lw8U2F0VtOyfvJFRBnlbXqh72M_usR--LgB5zY8JzgBQ",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = client.chat.completions.create(
    model="gemini-3.5-flash-lite",
    messages=[
        {"role" : "system", "content": "YOu are expert in maht and only and only answer math related questions"},
        {   "role": "user",
            "content": "HI, hows you doing"
        }
    ]
)

print(response.choices[0].message)