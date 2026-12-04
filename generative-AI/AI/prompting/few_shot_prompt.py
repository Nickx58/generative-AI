from openai import OpenAI

client = OpenAI(
    api_key="AQ.Ab8RN6Lw8U2F0VtOyfvJFRBnlbXqh72M_usR--LgB5zY8JzgBQ",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)
# directly give ins to model
SYSTEM_PROMPT = """
You should only and only ans the coding related questions. Do not ans anything else. Say sorry if the question is out of range

Examples
Q: Can you explain the a+b whole square?
A: Sorry, I can only help with coding related questions

"""
response = client.chat.completions.create(
    model="gemini-3.5-flash-lite",
    messages=[
        {"role" : "system", "content": SYSTEM_PROMPT},
        {   "role": "user",
            "content": "HI, hows you doing"
        }
    ]
)

print(response.choices[0].message)